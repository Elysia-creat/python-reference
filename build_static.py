"""把 Flask 站点导出为可离线双击打开的单目录静态站。"""

from __future__ import annotations

import html
import json
import re
import shutil
from pathlib import Path

from app import ENTRIES, app

BASE_DIR = Path(__file__).resolve().parent
OUT_DIR = BASE_DIR / "docs"
STATIC_DIR = OUT_DIR / "static"


def attr(value: str) -> str:
    return html.escape(value, quote=True)


def search_blob(entry: dict) -> str:
    parts = [
        entry["title"],
        entry.get("subtitle", ""),
        entry["category"],
        entry["kind"],
        *entry.get("aliases", []),
        *entry.get("tags", []),
        entry["summary"],
        entry.get("syntax", ""),
        *entry.get("description", []),
        entry["code"],
    ]
    return re.sub(r"\s+", " ", " ".join(parts)).strip().lower()


def rewrite(html_text: str, *, is_index: bool) -> str:
    prefix = "" if is_index else "../"
    home = "index.html" if is_index else "../index.html"
    random_href = "random.html" if is_index else "../random.html"

    html_text = html_text.replace(
        'src="/static/app.js"',
        f'src="{prefix}static/static.js"',
    )
    html_text = html_text.replace('href="/static/', f'href="{prefix}static/')
    html_text = html_text.replace('src="/static/', f'src="{prefix}static/')

    def entry_link(match: re.Match[str]) -> str:
        entry_id = match.group(1)
        entry_path = f"entry/{entry_id}.html" if is_index else f"{entry_id}.html"
        return f'href="{entry_path}"'

    html_text = re.sub(r'href="/entry/([^"]+)"', entry_link, html_text)
    html_text = re.sub(
        r'href="/\?([^"]*)"',
        lambda match: f'href="{home}?{match.group(1)}"',
        html_text,
    )
    html_text = html_text.replace('href="/#browse"', f'href="{home}#browse"')
    html_text = html_text.replace('href="/random"', f'href="{random_href}"')
    html_text = html_text.replace('href="/"', f'href="{home}"')
    html_text = html_text.replace('action="/"', f'action="{home}"')
    html_text = html_text.replace("<body>", f'<body data-home="{home}">')
    return html_text


EMPTY_STATE = """
        <div class="empty-state" id="static-empty" hidden>
          <div class="empty-icon" aria-hidden="true">?</div>
          <h3>没有找到匹配的条目</h3>
          <p>试试更短的关键词，或者换一个分类。</p>
          <div class="empty-actions">
            <a class="button button--dark" href="index.html">查看全部条目</a>
          </div>
        </div>
"""


def build_index(client) -> None:
    response = client.get("/")
    if response.status_code != 200:
        raise RuntimeError(f"index returned {response.status_code}")

    page = rewrite(response.get_data(as_text=True), is_index=True)

    for entry in ENTRIES:
        href = f"entry/{entry['id']}.html"
        needle = f'<a class="entry-card" href="{href}">'
        if needle not in page:
            raise RuntimeError(f"card not found for {entry['id']}")
        attributes = (
            f'data-search="{attr(search_blob(entry))}" '
            f'data-category="{attr(entry["category"])}" '
            f'data-kind="{attr(entry["kind"])}"'
        )
        page = page.replace(
            needle,
            f'<a class="entry-card" href="{href}" {attributes}>',
            1,
        )

    marker = page.rfind("</section>")
    if marker == -1:
        raise RuntimeError("results section not found")
    page = page[:marker] + EMPTY_STATE + page[marker:]
    (OUT_DIR / "index.html").write_text(page, encoding="utf-8")


def build_detail_pages(client) -> None:
    for entry in ENTRIES:
        response = client.get(f"/entry/{entry['id']}")
        if response.status_code != 200:
            raise RuntimeError(
                f"detail {entry['id']} returned {response.status_code}"
            )
        page = rewrite(response.get_data(as_text=True), is_index=False)
        (OUT_DIR / "entry" / f"{entry['id']}.html").write_text(
            page, encoding="utf-8"
        )


def build_random_page() -> None:
    ids = json.dumps([entry["id"] for entry in ENTRIES], ensure_ascii=False)
    page = f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <title>随便看看 · PyRef</title>
  <script>
    const ids = {ids};
    location.replace("entry/" + ids[Math.floor(Math.random() * ids.length)] + ".html");
  </script>
</head>
<body>
  <p>正在打开一条随机速查……</p>
</body>
</html>
"""
    (OUT_DIR / "random.html").write_text(page, encoding="utf-8")


def copy_assets() -> None:
    STATIC_DIR.mkdir(parents=True, exist_ok=True)
    for name in ("style.css", "favicon.svg", "static.js"):
        shutil.copy2(BASE_DIR / "static" / name, STATIC_DIR / name)
    (OUT_DIR / ".nojekyll").write_text("", encoding="utf-8")


def validate() -> None:
    pages = list(OUT_DIR.rglob("*.html"))
    absolute = []
    broken = []

    for page in pages:
        text = page.read_text(encoding="utf-8")
        for bad in ('href="/', 'src="/', 'action="/'):
            if bad in text:
                absolute.append((page, bad))

        for link in re.findall(r'(?:href|src)="([^"]+)"', text):
            if link.startswith(("#", "http:", "https:", "mailto:", "javascript:")):
                continue
            clean = link.split("#", 1)[0].split("?", 1)[0]
            if not clean:
                continue
            target = (page.parent / clean).resolve()
            if not target.exists():
                broken.append((page, link))

    if absolute:
        raise RuntimeError(f"absolute paths remain: {absolute[:5]}")
    if broken:
        raise RuntimeError(f"broken local links: {broken[:5]}")

    print(f"pages: {len(pages)}")
    print(f"details: {len(list((OUT_DIR / 'entry').glob('*.html')))}")
    print("local links: ok")


def main() -> None:
    if OUT_DIR.exists():
        shutil.rmtree(OUT_DIR)
    (OUT_DIR / "entry").mkdir(parents=True)
    copy_assets()

    app.config["TESTING"] = True
    with app.test_client() as client:
        build_index(client)
        build_detail_pages(client)
    build_random_page()
    validate()
    print(f"written to {OUT_DIR}")


if __name__ == "__main__":
    main()

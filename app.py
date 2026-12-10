"""PyRef：可搜索的 Python 基础速查站。"""

from __future__ import annotations

import secrets
from pathlib import Path

from flask import Flask, abort, redirect, render_template, request, url_for
from markupsafe import Markup
from pygments import highlight as pygments_highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import PythonLexer

from content import ENTRIES
from search import code_preview, highlight, search_entries

BASE_DIR = Path(__file__).resolve().parent

CATEGORIES = [
    "全部",
    "基础语法",
    "数据结构",
    "控制流",
    "函数",
    "面向对象",
    "异常处理",
    "文件与模块",
    "内置函数",
    "标准库",
]
KINDS = ["全部", "语法", "函数", "结构", "示例"]
KIND_SLUGS = {"语法": "syntax", "函数": "function", "结构": "structure", "示例": "example"}

ENTRY_BY_ID = {entry["id"]: entry for entry in ENTRIES}
if len(ENTRY_BY_ID) != len(ENTRIES):
    raise RuntimeError("条目 id 必须唯一")

app = Flask(__name__)
app.config["SECRET_KEY"] = "pyref-local-dev"


def render_code(code: str) -> Markup:
    """用 Pygments 生成带转义的 Python 代码 HTML。"""
    html = pygments_highlight(code, PythonLexer(), HtmlFormatter(nowrap=True))
    return Markup(html.rstrip("\n"))


app.jinja_env.filters["highlight"] = highlight
app.jinja_env.filters["code_preview"] = code_preview
app.jinja_env.filters["pygments"] = render_code
app.jinja_env.globals["kind_slug"] = lambda kind: KIND_SLUGS.get(kind, "syntax")


@app.context_processor
def inject_globals():
    return {
        "total_entries": len(ENTRIES),
        "categories": CATEGORIES,
        "kinds": KINDS,
    }


@app.template_global()
def index_url(**overrides) -> str:
    """带当前筛选条件生成首页链接，空值和“全部”不写进 URL。"""
    params = {
        "q": request.args.get("q", "").strip(),
        "category": request.args.get("category", "全部"),
        "kind": request.args.get("kind", "全部"),
    }
    params.update(overrides)
    clean = {
        key: value
        for key, value in params.items()
        if value and value != "全部"
    }
    return url_for("index", **clean)


@app.get("/")
def index():
    query = request.args.get("q", "").strip()[:80]
    category = request.args.get("category", "全部")
    kind = request.args.get("kind", "全部")

    if category not in CATEGORIES:
        category = "全部"
    if kind not in KINDS:
        kind = "全部"

    entries = search_entries(ENTRIES, query, category, kind)
    category_counts = {
        item: len(search_entries(ENTRIES, query, item, kind))
        for item in CATEGORIES
    }
    kind_counts = {
        item: len(search_entries(ENTRIES, query, category, item))
        for item in KINDS
    }
    return render_template(
        "index.html",
        query=query,
        category=category,
        kind=kind,
        entries=entries,
        result_count=len(entries),
        category_counts=category_counts,
        kind_counts=kind_counts,
    )


@app.get("/entry/<entry_id>")
def entry_detail(entry_id: str):
    entry = ENTRY_BY_ID.get(entry_id)
    if entry is None:
        abort(404)

    related = [
        ENTRY_BY_ID[related_id]
        for related_id in entry.get("related", [])
        if related_id in ENTRY_BY_ID
    ]

    siblings = [item for item in ENTRIES if item["category"] == entry["category"]]
    position = next(
        index for index, item in enumerate(siblings) if item["id"] == entry_id
    )
    previous_entry = siblings[position - 1] if position > 0 else None
    next_entry = siblings[position + 1] if position + 1 < len(siblings) else None

    return render_template(
        "detail.html",
        entry=entry,
        related=related,
        previous_entry=previous_entry,
        next_entry=next_entry,
    )


@app.get("/random")
def random_entry():
    entry = secrets.choice(ENTRIES)
    return redirect(url_for("entry_detail", entry_id=entry["id"]))


@app.errorhandler(404)
def not_found(_error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)

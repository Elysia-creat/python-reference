"""搜索、匹配高亮和代码预览。"""

from __future__ import annotations

import re

from markupsafe import Markup, escape


def search_entries(
    entries: list[dict],
    query: str = "",
    category: str = "全部",
    kind: str = "全部",
) -> list[dict]:
    """按关键词、分类和类型过滤条目，并按相关度排序。"""
    query = query.strip()
    terms = [term for term in re.split(r"\s+", query.casefold()) if term]

    filtered = [
        entry
        for entry in entries
        if (category == "全部" or entry["category"] == category)
        and (kind == "全部" or entry["kind"] == kind)
    ]
    if not terms:
        return filtered

    scored: list[tuple[int, dict]] = []
    for entry in filtered:
        fields = (
            (entry["title"], 12),
            (entry.get("subtitle", ""), 8),
            (" ".join(entry.get("aliases", [])), 7),
            (" ".join(entry.get("tags", [])), 6),
            (entry["summary"], 4),
            (entry.get("syntax", ""), 3),
            (" ".join(entry.get("description", [])), 3),
            (entry["code"], 2),
            (entry["category"], 2),
            (entry["kind"], 1),
        )

        total = 0
        for term in terms:
            term_score = sum(
                weight
                for text, weight in fields
                if term in text.casefold()
            )
            if term_score == 0:
                break
            total += term_score
        else:
            title = entry["title"].casefold()
            if query.casefold() == title:
                total += 60
            elif query.casefold() in title:
                total += 24
            if query.casefold() in entry["id"]:
                total += 12
            scored.append((total, entry))

    scored.sort(key=lambda pair: (-pair[0], pair[1]["title"]))
    return [entry for _, entry in scored]


def highlight(text: str, query: str) -> Markup:
    """安全地把命中的关键词包进 <mark>，其余内容做 HTML 转义。"""
    query = query.strip()
    if not query:
        return Markup(escape(text))

    terms = sorted(
        {term for term in re.split(r"\s+", query) if term},
        key=len,
        reverse=True,
    )
    if not terms:
        return Markup(escape(text))

    pattern = re.compile(
        "(" + "|".join(re.escape(term) for term in terms) + ")",
        re.IGNORECASE,
    )
    parts = pattern.split(text)
    output: list[str] = []
    for index, part in enumerate(parts):
        if index % 2 == 1:
            output.append(f"<mark>{escape(part)}</mark>")
        else:
            output.append(str(escape(part)))
    return Markup("".join(output))


def code_preview(code: str, max_lines: int = 3) -> str:
    """截取代码开头几行，用于结果卡片。"""
    lines = code.rstrip().splitlines()
    preview = "\n".join(lines[:max_lines])
    if len(lines) > max_lines:
        preview += "\n..."
    return preview

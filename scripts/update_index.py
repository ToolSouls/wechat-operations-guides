#!/usr/bin/env python3
from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ARTICLES_DIR = ROOT / "articles"
README_PATH = ROOT / "README.md"

CATEGORY_ORDER = [
    "起号与定位",
    "标题优化",
    "选题与热点",
    "内容写作",
    "内容改写",
    "排版与发布",
    "数据与复盘",
    "变现与增长",
]

FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n?", re.S)
H1_RE = re.compile(r"(?m)^#\s+(.+?)\s*#*\s*$")
MD_IMAGE_RE = re.compile(r"!\[[^\]]*\]\([^)]*\)")
MD_LINK_RE = re.compile(r"\[([^\]]+)\]\([^)]*\)")
INLINE_MARK_RE = re.compile(r"[*_~`]+|<[^>]+>")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return {}, text
    meta: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip().lower()
        value = value.strip().strip("\"'")
        if key:
            meta[key] = value
    return meta, text[match.end() :]


def plain_inline(value: str) -> str:
    text = MD_IMAGE_RE.sub("", value)
    text = MD_LINK_RE.sub(r"\1", text)
    text = INLINE_MARK_RE.sub("", text)
    return re.sub(r"\s+", " ", text).strip()


def first_description(body: str) -> str:
    in_fence = False
    for raw_line in body.splitlines():
        line = raw_line.strip()
        if line.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence or not line:
            continue
        if line.startswith(("#", "<", "!", "---")):
            continue
        line = re.sub(r"^(?:>\s*|[-*+]\s+|\d+[.、]\s+)", "", line)
        description = plain_inline(line)
        if description:
            return (
                description
                if len(description) <= 80
                else description[:78].rstrip("，。；：、 ") + "…"
            )
    return ""


def article_record(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8-sig")
    meta, body = parse_frontmatter(text)
    title_match = H1_RE.search(body)
    title = (
        meta.get("title")
        or (title_match.group(1).strip() if title_match else "")
        or path.stem
    )
    relative = path.relative_to(ROOT).as_posix()
    category_path = path.parent.relative_to(ARTICLES_DIR)
    category = (
        " / ".join(category_path.parts) if category_path.parts else "未分类"
    )
    description = (
        meta.get("description")
        or meta.get("summary")
        or first_description(body)
    )
    return {
        "title": title,
        "description": description,
        "category": category,
        "link": f"<./{relative}>",
        "path": relative,
    }


def category_sort_key(category: str) -> tuple[int, str]:
    try:
        return CATEGORY_ORDER.index(category), ""
    except ValueError:
        return len(CATEGORY_ORDER), category


def build_readme() -> str:
    grouped: dict[str, list[dict[str, str]]] = {}
    discovered: set[str] = set(CATEGORY_ORDER)
    if ARTICLES_DIR.exists():
        discovered.update(
            path.name
            for path in ARTICLES_DIR.iterdir()
            if path.is_dir() and not path.name.startswith(".")
        )
        for path in sorted(ARTICLES_DIR.rglob("*.md")):
            if path.name.lower() == "readme.md" or any(
                part.startswith(".") for part in path.parts
            ):
                continue
            record = article_record(path)
            grouped.setdefault(record["category"], []).append(record)

    lines = [
        "# 器灵AI · 公众号运营教程",
        "",
        "这里持续整理公众号起号、标题优化、内容写作、排版发布、数据复盘与增长方法，重点关注能落地、能复盘、能验证的实操内容。",
        "",
        "> 本页教程目录由 GitHub Actions 自动更新。新增或修改文章后，无需手动编辑 README。",
        "",
        "## 教程分类",
        "",
    ]

    if grouped:
        for category in sorted(grouped, key=category_sort_key):
            records = sorted(
                grouped[category], key=lambda item: (item["title"], item["path"])
            )
            lines.extend([f"### {category}（{len(records)}）", ""])
            for record in records:
                lines.append(f"- [{record['title']}]({record['link']})")
                if record["description"]:
                    lines.append(f"  - {record['description']}")
            lines.append("")
    else:
        lines.extend(["暂无文章。", ""])

    lines.extend(
        [
            "## 如何新增文章",
            "",
            "1. 在 `articles/对应栏目/` 下新建 `文章标题.md`。",
            "2. 文件第一行写 `# 文章标题`，后面放文章正文。",
            "3. 提交并推送到 `main`，GitHub Actions 会自动更新本页目录。",
            "",
            "当前栏目："
            + "、".join(
                f"`{category}`"
                for category in sorted(discovered, key=category_sort_key)
            )
            + "。",
            "",
            "## 关于器灵AI",
            "",
            "器灵AI面向内容创作者、运营团队和开发者，提供 AI 软件、Skills、开放 API 与实战教程。",
            "",
            "- 官网：<https://toolsoul.daniu7.cn>",
            "- 开放 API：<https://toolsoul.daniu7.cn/apis>",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    content = build_readme()
    if README_PATH.exists() and README_PATH.read_text(encoding="utf-8") == content:
        return
    README_PATH.write_bytes(content.encode("utf-8"))


if __name__ == "__main__":
    main()

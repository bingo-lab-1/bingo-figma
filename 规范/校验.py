#!/usr/bin/env python3
"""检查需求文档是否符合 规范/写作规范.md。

用法：在仓库根目录运行 python3 规范/校验.py，有问题时逐条输出并以 1 退出。
"""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import unquote

FEATURE_DIR = "功能"
SHARED_DOCS = {"功能/通用规则/README.md"}

META_ROWS = ["文档状态", "文档负责人", "Jira", "玩家端入口", "后台入口", "核对基线"]
DOC_STATUSES = {"草稿", "评审中", "已定稿"}
SECTIONS = ["目标", "背景", "前提", "需求", "交互与界面", "问题与结论", "不做"]
UI_SUBSECTIONS = ["页面与入口", "状态", "文案"]
REQUIREMENT_HEADER = ["编号", "标题", "用户故事", "重要性", "说明"]
QUESTION_HEADER = ["问题", "结论"]
IMPORTANCE = {"必须", "应该", "可以"}
EMPTY = "无。"

BANNED = [
    (re.compile(r"(?<!等)待(?:定|确认|补充)|TODO|TBD|FIXME"), "不确定的内容写进问题与结论"),
    (re.compile(r"您"), "称呼用“你”"),
    (re.compile(r"(?<![申邀提])请(?!求)"), "不用“请”"),
    (re.compile(r"简单地|轻松|只需"), "不用“简单”“轻松”“只需”"),
]
UNDECIDED = re.compile(r"未决定")
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿⭐⬆↔-↪]")
CJK = r"[一-鿿]"
ASCII_WORD = r"[A-Za-z0-9%]"
MISSING_SPACE = re.compile(rf"{CJK}{ASCII_WORD}|{ASCII_WORD}{CJK}")
HEADING_END = re.compile(r"[。．.：:；;，,]$")
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"}

# 原样引用的内容不检查用词和空格：行内代码、中文引号里的界面文案、粗体的界面元素、链接地址。
VERBATIM = re.compile(r"`[^`]*`|“[^”]*”|\*\*[^*]+\*\*|\]\([^)]*\)|<!--.*?-->")


@dataclass
class Report:
    root: Path
    problems: list[str] = field(default_factory=list)

    def add(self, path: Path, line: int, message: str) -> None:
        self.problems.append(f"{path.relative_to(self.root)}:{line}: {message}")


@dataclass
class Line:
    number: int
    text: str


def prose_lines(text: str) -> list[Line]:
    """返回代码块以外的行，行号从 1 开始。"""
    lines, fenced, fence = [], False, ""
    for number, raw in enumerate(text.splitlines(), 1):
        stripped = raw.strip()
        marker = re.match(r"^(`{3,}|~{3,})", stripped)
        if marker:
            if not fenced:
                fenced, fence = True, marker.group(1)
            elif stripped.startswith(fence) and stripped.strip("`~") == "":
                fenced = False
            continue
        if not fenced:
            lines.append(Line(number, raw))
    return lines


def table_cells(row: str) -> list[str]:
    return [cell.strip() for cell in row.strip().strip("|").split("|")]


def is_table_row(text: str) -> bool:
    return text.strip().startswith("|")


def is_separator(text: str) -> bool:
    return bool(re.fullmatch(r"\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?", text.strip()))


def read_table(lines: list[Line], start: int) -> tuple[list[str], list[tuple[int, list[str]]], int]:
    """从 start 读一张表，返回表头、数据行和表格之后的位置。"""
    header = table_cells(lines[start].text)
    rows, index = [], start + 2
    while index < len(lines) and is_table_row(lines[index].text):
        rows.append((lines[index].number, table_cells(lines[index].text)))
        index += 1
    return header, rows, index


def split_sections(lines: list[Line], level: int) -> list[tuple[Line, list[Line]]]:
    prefix = "#" * level + " "
    sections: list[tuple[Line, list[Line]]] = []
    for line in lines:
        if line.text.startswith(prefix):
            sections.append((line, []))
        elif sections:
            sections[-1][1].append(line)
    return sections


def content(lines: list[Line]) -> list[Line]:
    return [line for line in lines if line.text.strip()]


def check_feature_doc(path: Path, lines: list[Line], report: Report) -> None:
    body = content(lines)
    if not body or not body[0].text.startswith("# "):
        report.add(path, 1, "第一行应是“# 功能名称”")
        return
    if len(body) < 2 or is_table_row(body[1].text) or body[1].text.startswith("#"):
        report.add(path, body[0].number, "标题后先写一句功能介绍")
    check_meta(path, body, report)

    sections = split_sections(lines, 2)
    names = [heading.text[3:].strip() for heading, _ in sections]
    if names != SECTIONS:
        line = sections[0][0].number if sections else body[0].number
        report.add(path, line, f"二级标题应依次为 {'、'.join(SECTIONS)}，实际为 {'、'.join(names) or '无'}")
        return
    by_name = dict(zip(names, sections))
    check_requirements(path, *by_name["需求"], report)
    check_ui(path, *by_name["交互与界面"], report)
    check_questions(path, *by_name["问题与结论"], report)
    check_not_doing(path, *by_name["不做"], report)
    for name in ("目标", "背景", "前提"):
        heading, section = by_name[name]
        if not content(section):
            report.add(path, heading.number, f"{name}不能为空")


def check_meta(path: Path, body: list[Line], report: Report) -> None:
    start = next((i for i, line in enumerate(body) if is_table_row(line.text)), None)
    if start is None or table_cells(body[start].text) != ["项目", "内容"]:
        report.add(path, body[0].number, "介绍之后应是表头为“项目 | 内容”的元信息表")
        return
    _, rows, _ = read_table(body, start)
    keys = [cells[0] for _, cells in rows]
    if keys != META_ROWS:
        report.add(path, body[start].number, f"元信息表应依次为 {'、'.join(META_ROWS)}")
        return
    values = {cells[0]: (number, cells[1] if len(cells) > 1 else "") for number, cells in rows}
    for key, (number, value) in values.items():
        if not value:
            report.add(path, number, f"元信息“{key}”不能为空")
    number, status = values["文档状态"]
    if status not in DOC_STATUSES:
        report.add(path, number, f"文档状态应为 {'、'.join(sorted(DOC_STATUSES))} 之一")


def check_requirements(path: Path, heading: Line, section: list[Line], report: Report) -> None:
    start = next((i for i, line in enumerate(section) if is_table_row(line.text)), None)
    if start is None or table_cells(section[start].text) != REQUIREMENT_HEADER:
        report.add(path, heading.number, f"需求表的表头应为 {' | '.join(REQUIREMENT_HEADER)}")
        return
    _, rows, after = read_table(section, start)
    titles = []
    for expected, (number, cells) in enumerate(rows, 1):
        if len(cells) != len(REQUIREMENT_HEADER):
            report.add(path, number, "需求表每行应有 5 列")
            continue
        rid, title, story, importance, _ = cells
        if rid != f"R{expected}":
            report.add(path, number, f"需求编号应为 R{expected}")
        if not story.startswith("作为"):
            report.add(path, number, "用户故事应以“作为”开头")
        if importance not in IMPORTANCE:
            report.add(path, number, "重要性应为必须、应该或可以")
        titles.append(f"R{expected} {title}")
    if not rows:
        report.add(path, heading.number, "需求表至少有一条需求")
    details = [line for line in section[after:] if line.text.startswith("### ")]
    found = [line.text[4:].strip() for line in details]
    if found != titles:
        report.add(path, heading.number, "需求表之后应按顺序为每条需求写“### R<编号> <标题>”，标题与需求表一致")


def check_ui(path: Path, heading: Line, section: list[Line], report: Report) -> None:
    found = [line.text[4:].strip() for line in section if line.text.startswith("### ")]
    if found[: len(UI_SUBSECTIONS)] != UI_SUBSECTIONS:
        report.add(path, heading.number, f"交互与界面应以 {'、'.join(UI_SUBSECTIONS)} 三个小节开头")


def check_questions(path: Path, heading: Line, section: list[Line], report: Report) -> None:
    body = content(section)
    if [line.text.strip() for line in body] == [EMPTY]:
        return
    if not body or table_cells(body[0].text) != QUESTION_HEADER:
        report.add(path, heading.number, "问题与结论应是表头为“问题 | 结论”的表格，或写“无。”")


def check_not_doing(path: Path, heading: Line, section: list[Line], report: Report) -> None:
    body = content(section)
    if [line.text.strip() for line in body] == [EMPTY]:
        return
    if not body or any(not re.match(r"^\s*(- |\d+\. )", line.text) for line in body):
        report.add(path, heading.number, "不做应是列表，或写“无。”")


def check_wording(path: Path, lines: list[Line], report: Report) -> None:
    section = ""
    for line in lines:
        if line.text.startswith("## "):
            section = line.text[3:].strip()
        if line.text.startswith("#") and HEADING_END.search(line.text.strip()):
            report.add(path, line.number, "标题末尾不加标点")
        if EMOJI.search(line.text):
            report.add(path, line.number, "不用 emoji")
        text = VERBATIM.sub(" ", line.text)
        for pattern, message in BANNED:
            if pattern.search(text):
                report.add(path, line.number, message)
        if UNDECIDED.search(text) and section != "问题与结论":
            report.add(path, line.number, "“未决定”只用在问题与结论")
        if MISSING_SPACE.search(text):
            report.add(path, line.number, "中文与英文、数字之间加空格")


def check_links(path: Path, lines: list[Line], report: Report, referenced: set[Path]) -> None:
    for line in lines:
        for target in LINK.findall(line.text):
            if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                continue
            resolved = (path.parent / unquote(target.split("#", 1)[0])).resolve()
            if not resolved.exists():
                report.add(path, line.number, f"链接目标不存在：{target}")
            referenced.add(resolved)


def check_feature_map(root: Path, docs: list[Path], report: Report) -> None:
    readme = root / "README.md"
    linked = set()
    for line in prose_lines(readme.read_text(encoding="utf-8")):
        for target in LINK.findall(line.text):
            if target.startswith(f"{FEATURE_DIR}/"):
                linked.add((root / unquote(target.split("#", 1)[0])).resolve())
    for doc in docs:
        if doc.resolve() not in linked:
            report.add(doc, 1, "仓库首页的功能地图没有列出这篇文档")


def validate(root: Path) -> list[str]:
    report = Report(root)
    markdown = sorted(
        path for path in root.rglob("*.md") if not any(part.startswith(".") for part in path.relative_to(root).parts)
    )
    docs = [path for path in markdown if path.relative_to(root).parts[0] == FEATURE_DIR and path.name == "README.md"]
    referenced: set[Path] = set()
    for path in markdown:
        lines = prose_lines(path.read_text(encoding="utf-8"))
        relative = path.relative_to(root).as_posix()
        if path in docs and relative not in SHARED_DOCS:
            check_feature_doc(path, lines, report)
        check_wording(path, lines, report)
        check_links(path, lines, report, referenced)
    check_feature_map(root, docs, report)
    for image in sorted(root.rglob("*")):
        if image.suffix.lower() in IMAGE_SUFFIXES and not any(p.startswith(".") for p in image.relative_to(root).parts):
            if image.resolve() not in referenced:
                report.add(image, 1, "截图没有被任何文档引用")
    return report.problems


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    problems = validate(root)
    for problem in problems:
        print(problem)
    print(f"检查完成：{len(problems)} 个问题")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""初始化、索引和检查项目的 `.project-knowledge` 知识库。"""

from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

KNOWLEDGE_DIR = ".project-knowledge"
AUTO_START = "<!-- AUTO-INDEX:START -->"
AUTO_END = "<!-- AUTO-INDEX:END -->"

DOCUMENTS = {
    "INDEX.md": """# 项目知识索引

## 当前重点
- **当前目标**：[待补充]
- **当前里程碑**：[待补充]
- **关键约束**：[待补充]
- **主要风险**：[待补充]
- **待确认项**：[待补充]
- **最近同步**：[待补充]

## 使用说明

先从本文件定位任务相关条目，再读取对应知识文件。详细事实只维护在一个权威条目中，其他位置使用相对链接引用。

## 自动索引

<!-- AUTO-INDEX:START -->
尚无条目。
<!-- AUTO-INDEX:END -->
""",
    "requirements.md": """# 需求与验收

记录目标、范围、非目标、功能需求和可验证的验收标准。

<!-- 条目标题格式：## REQ-001 标题 -->
""",
    "workflows.md": """# 关键流程

记录参与者、前置条件、主流程、异常分支和状态转换。

<!-- 条目标题格式：## FLOW-001 标题 -->
""",
    "architecture.md": """# 架构与数据流

记录系统边界、组件关系、关键数据流和跨模块约束。

<!-- 条目标题格式：## ARCH-001 标题 -->
""",
    "modules.md": """# 模块地图

记录模块职责、公共接口、依赖关系、影响范围和测试入口。

<!-- 条目标题格式：## MOD-001 标题 -->
""",
    "rules.md": """# 项目规则

记录业务、技术、安全、兼容性和数据约束，以及明确例外。

<!-- 条目标题格式：## RULE-001 标题 -->
""",
    "operations.md": """# 固定操作与命令

记录经过验证、可重复执行的安装、运行、测试、部署、迁移和恢复步骤。

<!-- 条目标题格式：## OPS-001 标题 -->
""",
    "decisions.md": """# 决策记录

记录重要选择的上下文、备选方案、理由、后果和重审条件。

<!-- 条目标题格式：## DEC-001 标题 -->
""",
    "lessons.md": """# 可复用经验

记录已验证的问题根因、解决方式、适用边界和复用步骤。

<!-- 条目标题格式：## LESSON-001 标题 -->
""",
    "CHANGELOG.md": """# 项目知识变更日志

按时间倒序记录知识条目的新增、更新、废弃和审计修复；不要复制条目全文。
""",
}

ENTRY_PATTERN = re.compile(
    r"^##\s+((?:REQ|FLOW|ARCH|MOD|RULE|OPS|DEC|LESSON)-\d{3,})\s+(.+?)\s*$",
    re.MULTILINE,
)
LINK_PATTERN = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+\.md(?:#[^)]+)?)\)")


def knowledge_path(root: str) -> Path:
    return Path(root).expanduser().resolve() / KNOWLEDGE_DIR


def init_knowledge(root: str) -> int:
    directory = knowledge_path(root)
    directory.mkdir(parents=True, exist_ok=True)
    created = []
    preserved = []
    for name, content in DOCUMENTS.items():
        path = directory / name
        if path.exists():
            preserved.append(name)
            continue
        path.write_text(content, encoding="utf-8")
        created.append(name)
    print(f"知识库：{directory}")
    print(f"新建：{', '.join(created) if created else '无'}")
    print(f"保留：{', '.join(preserved) if preserved else '无'}")
    return update_index(root)


def collect_entries(directory: Path) -> tuple[list[tuple[str, str, str]], dict[str, list[str]]]:
    entries: list[tuple[str, str, str]] = []
    locations: dict[str, list[str]] = defaultdict(list)
    for name in DOCUMENTS:
        if name in {"INDEX.md", "CHANGELOG.md"}:
            continue
        path = directory / name
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        for match in ENTRY_PATTERN.finditer(text):
            entry_id, title = match.groups()
            entries.append((entry_id, title.strip(), name))
            locations[entry_id].append(name)
    entries.sort(key=lambda item: (item[0].split("-")[0], int(item[0].split("-")[1])))
    return entries, locations


def anchor_for(entry_id: str, title: str) -> str:
    raw = f"{entry_id} {title}".strip().lower()
    raw = re.sub(r"[^\w\-\u4e00-\u9fff ]", "", raw)
    return raw.replace(" ", "-")


def render_index(entries: list[tuple[str, str, str]]) -> str:
    if not entries:
        return "尚无条目。"
    groups: dict[str, list[tuple[str, str, str]]] = defaultdict(list)
    for entry in entries:
        groups[entry[2]].append(entry)
    lines = []
    for name in DOCUMENTS:
        if name not in groups:
            continue
        lines.append(f"### [{name}]({name})")
        for entry_id, title, filename in groups[name]:
            anchor = anchor_for(entry_id, title)
            lines.append(f"- [{entry_id} {title}]({filename}#{anchor})")
        lines.append("")
    return "\n".join(lines).rstrip()


def update_index(root: str) -> int:
    directory = knowledge_path(root)
    index_path = directory / "INDEX.md"
    if not index_path.exists():
        print(f"错误：缺少 {index_path}，请先执行 init。", file=sys.stderr)
        return 1
    text = index_path.read_text(encoding="utf-8")
    if AUTO_START not in text or AUTO_END not in text:
        print("错误：INDEX.md 缺少自动索引标记，未修改文件。", file=sys.stderr)
        return 1
    entries, _ = collect_entries(directory)
    generated = render_index(entries)
    before, remainder = text.split(AUTO_START, 1)
    _, after = remainder.split(AUTO_END, 1)
    updated = f"{before}{AUTO_START}\n{generated}\n{AUTO_END}{after}"
    index_path.write_text(updated, encoding="utf-8")
    print(f"索引已更新：{len(entries)} 个条目。")
    return 0


def check_knowledge(root: str) -> int:
    directory = knowledge_path(root)
    errors: list[str] = []
    warnings: list[str] = []
    if not directory.is_dir():
        print(f"错误：知识库不存在：{directory}", file=sys.stderr)
        return 1

    for name in DOCUMENTS:
        if not (directory / name).exists():
            errors.append(f"缺少必需文件：{name}")

    entries, locations = collect_entries(directory)
    for entry_id, files in locations.items():
        if len(files) > 1:
            errors.append(f"重复 ID：{entry_id} 出现在 {', '.join(files)}")

    for path in directory.glob("*.md"):
        text = path.read_text(encoding="utf-8")
        for target in LINK_PATTERN.findall(text):
            target_file = target.split("#", 1)[0]
            if target_file.startswith(("http://", "https://")):
                continue
            if not (path.parent / target_file).resolve().exists():
                errors.append(f"失效链接：{path.name} -> {target}")
        if "[待补充]" in text and path.name != "INDEX.md":
            warnings.append(f"存在待补充占位：{path.name}")

    for message in errors:
        print(f"ERROR: {message}")
    for message in warnings:
        print(f"WARN: {message}")
    print(f"检查完成：{len(entries)} 个条目，{len(errors)} 个错误，{len(warnings)} 个警告。")
    return 1 if errors else 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    for command, help_text in (
        ("init", "创建缺失的知识库文件，不覆盖已有内容"),
        ("index", "根据稳定 ID 标题更新 INDEX.md 自动索引"),
        ("check", "检查必需文件、重复 ID 和失效 Markdown 链接"),
    ):
        subparser = subparsers.add_parser(command, help=help_text)
        subparser.add_argument("--root", default=".", help="目标项目根目录，默认当前目录")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if args.command == "init":
        return init_knowledge(args.root)
    if args.command == "index":
        return update_index(args.root)
    return check_knowledge(args.root)


if __name__ == "__main__":
    raise SystemExit(main())

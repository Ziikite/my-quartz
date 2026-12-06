from pathlib import Path
import json
import re
import subprocess

ROOT = Path("content")
CATEGORIES = {
    "UX-Research": "UX·리서치",
    "AI-Automation": "AI·자동화",
    "Product-Business": "제품·비즈니스",
    "Life-Productivity": "생활·생산성",
}


def note_title(path):
    text = path.read_text(encoding="utf-8")
    frontmatter = text.split("\n---\n", 1)[0] if text.startswith("---\n") else ""
    match = re.search(r"^title:\s*(.+)$", frontmatter, flags=re.M)
    if not match:
        raise SystemExit(f"Public summary missing title: {path}")
    value = match.group(1).strip()
    if value.startswith('"'):
        value = json.loads(value)
    elif value.startswith("'") and value.endswith("'"):
        value = value[1:-1].replace("''", "'")
    return value.replace("[", "").replace("]", "")


def last_commit(paths):
    dates = {}
    data = subprocess.check_output(
        ["git", "log", "--format=@%ct", "--name-only", "--", "content/Summaries"],
        text=True,
    )
    stamp = 0
    for line in data.splitlines():
        if line.startswith("@") and line[1:].isdigit():
            stamp = int(line[1:])
        elif line in paths:
            dates.setdefault(line, stamp)
    return dates


def main():
    groups = {folder: [] for folder in CATEGORIES}
    paths = {}
    for folder in CATEGORIES:
        for path in (ROOT / "Summaries" / folder).glob("*.md"):
            if path.is_symlink() or not re.fullmatch(r"[a-z0-9-]+", path.stem):
                raise SystemExit(f"Unsupported public summary path: {path}")
            href = f"summaries/{folder.lower()}/{path.stem}"
            link = f"- [{note_title(path)}]({href})"
            paths[path.as_posix()] = (folder, href, link)
    if not paths:
        raise SystemExit("No public summaries found")
    dates = last_commit(paths)
    keys = sorted(paths, key=lambda path: (-dates.get(path, 0), paths[path][1]))
    for key in keys:
        folder, _, link = paths[key]
        groups[folder].append(link)
    lines = [
        "---", "title: 전체 노트", "---", "",
        "새로 올라온 글과 이전 글을 한곳에서 볼 수 있어요. 아래 주제별 목록에서 모든 공개 요약을 찾을 수 있어요.",
        "", "## 최근 추가", "",
    ]
    lines.extend(paths[key][2] for key in keys[:5])
    for folder, label in CATEGORIES.items():
        if groups[folder]:
            lines.extend(["", f"## {label}", "", *groups[folder]])
    (ROOT / "previous-notes.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

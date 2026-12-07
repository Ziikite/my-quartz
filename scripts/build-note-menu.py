from pathlib import Path
import json
import re
import subprocess

ROOT = Path("content")
# Keep the older archive in the collection without treating batch restoration as new publication.
LEGACY_RESTORATION = "9000c39ba5ff54fa1fa4342be7a38cfec8b3df51"
CATEGORIES = {
    "UX-Research": "UX·리서치",
    "AI-Automation": "AI·자동화",
    "Product-Business": "제품·비즈니스",
    "Life-Productivity": "생활·생산성",
    "Service-Planning": "서비스 기획",
    "Design-Reference": "디자인 레퍼런스",
    "Book-Reviews": "독후감",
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


def registration(paths):
    dates = {}
    data = subprocess.check_output(
        ["git", "log", "--diff-filter=A", "--format=@%ct:%H", "--name-only", "--", "content/Summaries"],
        text=True,
    )
    stamp, commit = 0, ""
    for line in data.splitlines():
        if line.startswith("@"):
            seconds, commit = line[1:].split(":", 1)
            stamp = int(seconds)
        elif line in paths:
            dates[line] = (commit == LEGACY_RESTORATION, stamp)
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
    dates = registration(paths)
    keys = sorted(paths, key=lambda path: (dates.get(path, (True, 0))[0], -dates.get(path, (True, 0))[1], paths[path][1]))
    for key in keys:
        folder, _, link = paths[key]
        groups[folder].append(link)
    latest = [paths[key][2] for key in keys[:5]]
    home = [
        "---", "title: 공개 노트", "---", "",
        "공개 웹 글에서 실무에 적용해 볼 만한 내용을 짧게 정리합니다.",
        "", "## 최근 등록", "", *latest,
    ]
    lines = [
        "---", "title: 전체 노트", "aliases:", "  - previous-notes", "---", "",
        "공개 요약을 주제별로 모았습니다.",
        "", "## 최근 등록", "", *latest,
    ]
    for folder, label in CATEGORIES.items():
        if groups[folder]:
            lines.extend(["", f"## {label}", "", *groups[folder]])
    (ROOT / "index.md").write_text("\n".join(home) + "\n", encoding="utf-8")
    (ROOT / "all-notes.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

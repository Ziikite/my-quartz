from html import escape
from pathlib import Path
from urllib.parse import quote
import re
import sys

topics = {
    "UX-Research": "UX·리서치",
    "AI-Automation": "AI·자동화",
    "Product-Business": "제품·비즈니스",
    "Life-Productivity": "생활·생산성",
}
root = Path(sys.argv[1])
cards = []
for md in sorted(Path("content/Summaries").glob("*/*.md"), key=lambda p: str(p).casefold()):
    topic = md.parent.name
    if topic not in topics:
        continue
    head = md.read_text(encoding="utf-8").split("---", 2)
    title = re.search(r"^title:\s*(.*?)\s*$", head[1], re.M) if len(head) == 3 else None
    text = title.group(1).strip().strip('"').strip("'") if title else md.stem
    slug = md.stem.lower().replace(" ", "-")
    url = f"summaries/{topic.lower()}/{quote(slug, safe='-')}"
    if not ((root / (url + ".html")).is_file() or (root / url).is_file()):
        # The generated filesystem contains unicode names before URL encoding.
        raw_path = f"summaries/{topic.lower()}/{slug}"
        if not ((root / (raw_path + ".html")).is_file() or (root / raw_path).is_file()):
            sys.exit(f"Expected public article missing from generated site: {url}")
    cards.append(f'<a class="card" data-topic="{topic}" href="{escape(url)}"><em>{escape(topics[topic])}</em><h3>{escape(text)}</h3><span>노트 읽기 ↗</span></a>')
template = Path("design/home.html").read_text(encoding="utf-8")
(root / "index.html").write_text(template.replace("%%COUNT%%", str(len(cards))).replace("%%CARDS%%", "\n".join(cards)), encoding="utf-8")

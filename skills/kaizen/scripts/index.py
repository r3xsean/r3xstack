"""Build a kaizen record's index.md from its item files.

Usage: python index.py <record folder>
Writes <record folder>/index.md and prints its path and the count per verdict.
"""

import re
import sys
from collections import Counter
from pathlib import Path

VERDICT_ORDER = ["do", "batch", "wait", "open", "drop"]
VERDICT_LABEL = {"do": "Do", "batch": "Batch", "wait": "Waiting", "open": "Not judged yet", "drop": "Dropped"}


def field(text, name):
    m = re.search(r"^\s*(?:- )?(?:\*\*)?" + re.escape(name) + r"(?:\*\*)?:\s*(.+)$", text, re.M)
    return m.group(1).strip() if m else ""


def parse_item(path):
    title, header, debate, current = path.stem, {}, [], None
    for line in path.read_text(encoding="utf-8").splitlines():
        if current is None and line.startswith("# "):
            title = line[2:].strip()
        elif line.startswith("## "):
            current = line[3:].strip()
        elif current is None:
            m = re.match(r"^([A-Z][A-Za-z ]+):\s*(.*)$", line)
            if m:
                header[m.group(1).strip()] = m.group(2).strip()
        elif current == "Debate":
            debate.append(line)
    verdict_text = header.get("Verdict", "") or field("\n".join(debate), "Verdict")
    verdict = (verdict_text.split() or ["open"])[0].lower().strip(":,.;")
    return {
        "slug": path.stem,
        "title": title,
        "header": header,
        "verdict": verdict if verdict in VERDICT_LABEL else "open",
        "verdict_text": verdict_text or "open",
    }


def build(folder):
    items = [parse_item(p) for p in sorted((folder / "items").glob("*.md"))] if (folder / "items").is_dir() else []
    index = ["# Index", "", "| Item | Verdict | Status | Theme | Goal |", "|---|---|---|---|---|"]
    for i in items:
        cells = [i["slug"], i["verdict_text"], i["header"].get("Status", ""), i["header"].get("Theme", ""), i["title"]]
        index.append("| %s |" % " | ".join(c.replace("|", "/") for c in cells))
    target = folder / "index.md"
    target.write_text("\n".join(index) + "\n", encoding="utf-8")
    return target, Counter(i["verdict"] for i in items)


def main():
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_dir():
        sys.exit("usage: python index.py <record folder>")
    target, counts = build(Path(sys.argv[1]))
    print(target.resolve())
    print(", ".join("%s %d" % (VERDICT_LABEL[v], counts[v]) for v in VERDICT_ORDER if counts[v]) or "no items")


if __name__ == "__main__":
    main()

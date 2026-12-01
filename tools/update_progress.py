#!/usr/bin/env python3
"""Build an optional source index from rating folders, without filename IDs."""
from pathlib import Path
from urllib.parse import quote
import re

ROOT = Path(__file__).resolve().parents[1]

def title(stem):
    stem = re.sub(r"^(?:\d+[A-Z][0-9]*|[A-Z][0-9]*)[_ -]+", "", stem)
    return re.sub(r"[_ -]+", " ", stem).strip()

def escape(text):
    return text.replace("\\", "\\\\").replace("|", "\\|").replace("[", "\\[").replace("]", "\\]")

def main():
    folders = sorted((p for p in ROOT.iterdir() if p.is_dir() and re.fullmatch(r"[0-9]+", p.name)), key=lambda p: (int(p.name), p.name))
    lines = ["# Problem index", "", "[Back to Hikmarith](../README.md)", ""]
    total = 0
    for folder in folders:
        files = sorted((p for p in folder.rglob("*.cpp") if p.is_file() and not any(part.startswith(".") or part in {"build", "bin"} for part in p.relative_to(folder).parts)), key=lambda p: p.relative_to(folder).as_posix().casefold())
        if not files:
            continue
        lines.extend([f"## {folder.name}", "", "| Problem | Source |", "| :--- | :--- |"])
        for path in files:
            name = escape(title(path.stem) or path.stem)
            url = "../" + quote(path.relative_to(ROOT).as_posix())
            lines.append(f"| {name} | [C++]({url}) |")
        lines.append("")
        total += len(files)
    if not total:
        lines.extend(["No solutions yet.", ""])
    target = ROOT / "docs" / "problem-index.md"
    target.parent.mkdir(exist_ok=True)
    target.write_text("\n".join(lines), encoding="utf-8")
    print(f"Indexed {total} C++ files. Original filenames and README preserved.")

if __name__ == "__main__":
    main()

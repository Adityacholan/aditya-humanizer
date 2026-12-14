"""Save a searchable text copy of every PDF that does not have one yet.

Usage: python -I extract_papers.py PAPERS_FOLDER
Text copies go to PAPERS_FOLDER/_text with the same folder layout. PDFs are only read.
"""
import pathlib
import sys

import pymupdf

pymupdf.TOOLS.mupdf_display_errors(False)
root = pathlib.Path(sys.argv[1])
made, problems = 0, []
for pdf in sorted(root.rglob("*.pdf")):
    name = pdf.relative_to(root)
    txt = (root / "_text" / name).with_suffix(".txt")
    if txt.exists():
        continue
    try:
        with pymupdf.open(pdf) as doc:
            pages = [f"=== page {i} ===\n{page.get_text()}" for i, page in enumerate(doc, 1)]
    except Exception as e:
        problems.append(f"{name}: {e}")
        continue
    if sum(map(len, pages)) < 500 * len(pages):
        problems.append(f"{name}: little or no text, may be scanned")
    txt.parent.mkdir(parents=True, exist_ok=True)
    txt.write_text("\n".join(pages), encoding="utf-8", errors="replace")
    made += 1
print(f"{made} new text copies")
print("\n".join(problems))

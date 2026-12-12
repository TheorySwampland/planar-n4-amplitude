"""Check the four completed latexmk builds and optionally copy the review PDFs."""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
import re
import shutil
import subprocess
import xml.etree.ElementTree as etree


ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "output" / "pdf"
PRIVATE = re.compile(
    r"file:/|/(?:Users|home|private|mnt|tmp)/|\.codex\d*|@localhost|hc\s+send|"
    r"\bpaper-\d+\b|\b(?:Owner|Lacia)\b|\bTODO\b|\bFIXME\b", re.I
)
LOG_ISSUE = re.compile(
    r"^(?:!|Overfull|Underfull|Missing character|.*(?:Warning:|Error:)|"
    r".*undefined (?:references|citations)|.*multiply defined|.*Rerun to get)", re.M
)
LABEL = re.compile(r"^\\newlabel\{([^}]+)\}\{\{([^}]+)\}", re.M)
BIB = re.compile(r"^\\bibcite\{([^}]+)\}\{([^}]+)\}", re.M)


def require(ok, reason):
    if not ok:
        raise SystemExit(reason)


def capture(*args):
    child = subprocess.run(args, capture_output=True, check=True, encoding="utf-8")
    require(not child.stderr, child.stderr)
    return child.stdout


def scan(name, build):
    pdf = build / (name + ".pdf")
    log = (build / (name + ".log")).read_text()
    aux = (build / (name + ".aux")).read_text()
    issue = LOG_ISSUE.search(log)
    require(not issue, f"{name} log issue {issue and issue.group(0)}")
    require("Output written on " in log, f"Build did not finish for {name}")
    require("This is XeTeX" in log, f"Wrong engine for {name}")
    labels, refs = LABEL.findall(aux), BIB.findall(aux)
    require(len(dict(labels)) == len(labels), f"Repeated label in {name}")
    paper = name.startswith("paper-")
    require(len(refs) == (13 if paper else 6), f"Unexpected bibliography in {name}")
    if paper:
        numbers = [int(n) for key, n in labels if key.startswith("eq:")]
        require(numbers == list(range(1, 48)), f"Equation numbering changed in {name}")
        require(dict(labels)["thm:main"] == "1.1", "Main target moved")
    info = capture("pdfinfo", pdf)
    md = {k: v.strip() for line in info.splitlines() for k, _, v in [line.partition(":")]}
    require(not md.get("Author") and md.get("Title"), f"Check byline or title of {name}")
    require(md.get("JavaScript") == "no" and md.get("Encrypted") == "no", name)
    urls = {row.split()[-1] for row in capture("pdfinfo", "-url", pdf).splitlines()[1:] if row.strip()}
    require(urls and all(url.startswith(("https://arxiv.org/abs/", "https://doi.org/",
                                         "https://github.com/")) for url in urls), name)
    content = capture("pdftotext", "-layout", pdf, "-")
    combined = "\n".join([content, info, capture("pdfinfo", "-meta", pdf), *urls])
    require(not PRIVATE.search(combined), f"Private marker or unfinished text in {name}")
    require("??" not in content and "\ufffd" not in content, f"Missing text in {name}")
    normalized = lambda s: "".join(s.split()).replace("–", "-")
    require(normalized(md["Title"]) in normalized(content[:240]), f"Title mismatch in {name}")
    require(("参考文献" if paper else "主要文献") in content if name.endswith("-zh")
            else not re.search("[\u4e00-\u9fff]", content), f"Language check failed for {name}")
    fonts = capture("pdffonts", pdf).splitlines()[2:]
    require(fonts and all(row.split()[-5] == "yes" for row in fonts), f"Unembedded font in {name}")
    xml = etree.fromstring(capture("pdftotext", "-bbox", pdf, "-"))
    pages = xml.findall(".//{*}page")
    require(len(pages) == int(md["Pages"]), f"Page mismatch for {name}")
    if not paper:
        require(len(pages) == 2, f"Unexpected note length for {name}")
    heights = []
    for n, page in enumerate(pages, 1):
        words = page.findall(".//{*}word")
        w, h = (float(page.get(key)) for key in ("width", "height"))
        require(words, f"Empty page at {name} {n}")
        box = lambda field, fn: fn(float(item.get(field)) for item in words)
        x0, x1 = box("xMin", min), box("xMax", max)
        y0, y1 = box("yMin", min), box("yMax", max)
        require(x0 >= 18 and x1 <= w - 18 and y0 >= 15 and y1 <= h - 15,
                f"Check margins at {name} {n} {x0, x1, y0, y1}")
        body = [float(item.get("yMax")) for item in words if 65 < float(item.get("yMax")) < h - 51]
        require(body, f"Missing body at {name} {n}")
        heights.append(round(max(body)))
    print(f"{name}  {len(pages)} pages, {len(labels)} labels, {len(refs)} references, "
          f"{len(urls)} external targets, {len(fonts)} embedded fonts")
    print(f"  final body baselines in points from the top {heights}")
    return pdf, (labels, refs, urls)


def printed_content(pdf):
    """Compare running heads separately, so a page break cannot interrupt an equation."""
    result, heads = [], []
    for number, page in enumerate(capture("pdftotext", "-layout", pdf, "-").split("\f"), 1):
        if not page.strip():
            continue
        lines = [s.strip() for s in page.splitlines() if s.strip()]
        require(lines.pop() == str(number), f"Check page number {number} in {pdf.name}")
        if number > 1:
            heads.append("".join(lines.pop(0).split()))
        result.extend(lines)
    return heads, "".join("".join(result).split())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--copy", action="store_true", help="place the four files in output/pdf")
    parser.add_argument("--build", default=".aux", help="latexmk output directory under this source tree")
    parser.add_argument("--compare-text", action="store_true",
                        help="compare extracted text against the four local review copies")
    args = parser.parse_args()
    build = (ROOT / args.build).resolve()
    require(ROOT in build.parents, "The build must be in the article directory")
    require(not (args.copy and args.compare_text), "Text comparison should only read existing copies")
    files = []
    for kind in ("paper", "significance"):
        en, en_data = scan(kind + "-en", build)
        zh, zh_data = scan(kind + "-zh", build)
        require(en_data == zh_data, f"Compare bilingual anchors, citations and URLs for {kind}")
        files.extend([en, zh])
    if args.copy:
        require(DEST.resolve() == DEST, "Unexpected symlink in destination")
        DEST.mkdir(parents=True, exist_ok=True)
    for pdf in files:
        dst = DEST / pdf.name
        if args.copy:
            require(not dst.is_symlink(), f"Unexpected symlink for {pdf.name}")
            shutil.copyfile(pdf, dst)
        if args.compare_text:
            require(printed_content(dst) == printed_content(pdf),
                    f"Extracted text or running heads differ in {pdf.name}")
        elif dst.exists():
            require(dst.read_bytes() == pdf.read_bytes(), f"Stale review copy for {pdf.name}")
        print(f"{hashlib.sha256(pdf.read_bytes()).hexdigest()}  {pdf.name}")


if __name__ == "__main__":
    main()

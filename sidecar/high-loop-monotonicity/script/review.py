"""Check single-language PDFs and, optionally, the logs of four XeLaTeX builds.

Standard library plus Poppler. The default mode works in an extracted archive.
No TeX, arithmetic replay or network access is started here.
"""
from collections import Counter
from pathlib import Path
import argparse
import hashlib
import json
import re
import shutil
import subprocess
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "output" / "pdf"
NAMES = ("paper-en", "paper-zh", "significance-en", "significance-zh")
BAD_LOG = re.compile(
    r"Overfull|Underfull|Missing character|Undefined control sequence|"
    r"LaTeX (?:Font )?(?:Warning|Error):|Package .+? (?:Warning|Error):|"
    r"multiply defined|undefined references|Fatal error|^!", re.M
)
LEAK = re.compile(
    r"(?:file://|/(?:Users|home|private|tmp)/|[A-Z]:\\(?:Users|Documents)\\|"
    r"@[\w.-]+\.(?:org|com|edu)\b|\blocalhost\b|\.git/|\.synctex)", re.I
)


def ensure(ok, why):
    if not ok:
        raise ValueError(why)


def capture(*args):
    result = subprocess.run(args, check=True, capture_output=True, encoding="utf8")
    ensure(not result.stderr.strip(), result.stderr[:450])
    return result.stdout


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def pairs(s):
    """The two braced arguments of each literal language-selection macro."""
    for start in re.finditer(r"\\bi\{", s):
        offset = start.end()-1
        pair = []
        for _ in range(2):
            while s[offset].isspace():
                offset += 1
            ensure(s[offset] == "{", "Malformed language selection")
            depth, end = 1, offset+1
            while depth:
                if s[end] == "\\":
                    end += 2
                    continue
                depth += (s[end] == "{") - (s[end] == "}")
                end += 1
            pair.append(s[offset+1:end-1])
            offset = end
        yield s.count("\n", 0, start.start())+1, pair


def formulae(s):
    parts = re.findall(r"\$([^$]*)\$",s)
    return Counter(re.sub(r"\s+", "", x) for x in parts)


def refs(s):
    return Counter(re.findall(r"\\(?:cite(?:\[[^]]*\])?|ref|eqref|thm|lem|sect|QEDref)\{([^}]*)\}", s))


def text_checks():
    total = count = 0
    for p in [*sorted((ROOT/"article").glob("*.tex")), ROOT/"significance.tex"]:
        s = p.read_text()
        ensure(not LEAK.search(s), f"Check private material in {p.name}")
        for n, (en, zh) in pairs(s):
            where = f"{p.name}, line {n}"
            ensure(not re.search("[\u3400-\u9fff]", en), "Chinese in English selection at "+where)
            ensure(formulae(en) == formulae(zh), "Different inline mathematics at "+where)
            ensure(refs(en) == refs(zh), "Different cross-references at "+where)
            total += 1
            count += sum(formulae(en).values())
    rows = (ROOT/"article/line-table.tex").read_text()
    table = json.loads((ROOT/"certificate/fifth/harmonic.json").read_text())
    cells = re.findall(r"\$(\d+)\$ & \$(-?\d+)\$ & \$(.*?)\$", rows)
    ensure(len(cells) == 42 and sorted(int(i) for i,_,_ in cells) == list(range(42)), "Table indexing")
    for index, line, first in cells:
        n = int(index)
        ensure(int(line) == table["line"][n], "Pure coefficient mismatch")
        ensure((first == r"\text{--}") if not n else (int(first) == table["first"][n-1]),
               "First normal mismatch")
    return {"paired_selections": total, "paired_inline_expressions": count, "five_loop_rows": len(cells)}


def check_pdf(path, paper, zh):
    md = dict(re.findall(r"^([^:\n]+):[ \t]*(.*)$", capture("pdfinfo",path), re.M))
    pages = int(md["Pages"])
    ensure(pages >= 20 if paper else pages == 2, f"Unexpected page count in {path.name}")
    ensure(not md.get("Author") and md.get("Creator") == "XeLaTeX", "Check metadata in "+path.name)
    ensure(md["Encrypted"] == "no" and md["JavaScript"] == "no", "Unexpected PDF features")
    plain = capture("pdftotext","-layout",path,"-")
    links = sorted(set(re.findall(r"https://[^\s]+", capture("pdfinfo","-url",path))))
    visible = plain + str(md) + "\n".join(links)
    ensure("??" not in plain and "\ufffd" not in plain, "Missing PDF text in "+path.name)
    ensure(not LEAK.search(visible), "Check PDF for private information in "+path.name)
    ensure(bool(re.search("[\u3400-\u9fff]",plain)) == zh, "Language selection in "+path.name)
    if zh:
        ensure(not re.search(r"(?:Abstract|Theorem +1\.2|The sign problem|What the four-)", plain),
               "English prose in Chinese edition")
    norm = lambda t: "".join(t.split()).replace("–","-")
    ensure(norm(md["Title"]) in norm(plain[:220]), "Title mismatch in "+path.name)
    for phrase in (("参考文献","条件性结果","定理1.2") if zh else
                   ("References","Conditionalresult","Theorem1.2")) if paper else (
                   ("成果重要性说明","尚待核验") if zh else ("Researchsignificance","Whatremainstobechecked")):
        ensure(phrase in norm(plain), f"{phrase} missing in {path.name}")
    ensure(("41,391" in plain or "41391" in plain or "41391" in norm(plain)) and
           ("48,474" in plain or "48474" in plain or "48474" in norm(plain)), "Missing counts")
    fonts = capture("pdffonts",path).splitlines()[2:]
    ensure(fonts and all(row.split()[-5] == "yes" for row in fonts), "Unembedded font in "+path.name)
    xml = ET.fromstring(capture("pdftotext","-bbox",path,"-"))
    sections = xml.findall(".//{*}page")
    ensure(len(sections) == pages, "Page count mismatch")
    for i, page in enumerate(sections, 1):
        words = page.findall(".//{*}word")
        w,h = float(page.get("width")),float(page.get("height"))
        ensure(words, f"Blank page {i}")
        for word in words:
            x0,y0,x1,y1 = [float(word.get(a)) for a in ("xMin","yMin","xMax","yMax")]
            ensure(15 <= x0 <= x1 <= w-15 and 12 <= y0 <= y1 <= h-12,
                   f"Off-page text in {path.name} page {i}: {word.text}")
    return {"pages":pages, "title":md["Title"],"sha256":digest(path),
            "fonts_embedded":len(fonts), "external_links":len(links)},links


def check_log(build, name):
    log = (build/(name+".log")).read_text(errors="replace")
    issues = BAD_LOG.findall(log)
    ensure(not issues, name+" log contains "+str(issues[:8]))
    ensure("Output written on" in log, "No successful build for "+name)
    aux = (build/(name+".aux")).read_text()
    labels = dict(re.findall(r"^\\newlabel\{([^}]+)\}\{\{([^}]*)\}", aux, re.M))
    cites = dict(re.findall(r"^\\bibcite\{([^}]+)\}\{([^}]+)\}", aux, re.M))
    cited = {item for group in re.findall(r"^\\citation\{([^}]+)\}", aux, re.M) for item in group.split(",")}
    ensure(cited == set(cites), "Unresolved or unused citations in "+name)
    if name.startswith("paper"):
        ensure(len(cites) == 16 and labels["th:main"] == "1.2" and labels["th:face"] == "A.1",
               "Unexpected paper labels")
    return labels,cites


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--build",type=Path,help="check PDF, log and aux in a completed build directory")
    ap.add_argument("--install",action="store_true",help="copy checked PDFs and record their checks")
    args = ap.parse_args()
    ensure(not args.install or args.build, "--install requires --build")
    build = args.build.resolve() if args.build else None
    directory = build or TARGET
    report = {"source":text_checks(),"pdf":{}}
    urls, aux = {}, {}
    for name in NAMES:
        path = directory/(name+".pdf")
        data, links = check_pdf(path,name.startswith("paper"),name.endswith("-zh"))
        report["pdf"][name] = data
        urls[name] = links
        if build:
            aux[name] = check_log(build,name)
    for doc in ["paper","significance"]:
        a,b = doc+"-en",doc+"-zh"
        ensure(urls[a] == urls[b],"Different links in "+doc)
        if build:
            ensure(aux[a] == aux[b],"Different labels or citations in "+doc)
    if build:
        labels,cites = aux["paper-en"]
        report["build"] = {"labels":len(labels), "equations":sum(k.startswith("eq:") for k in labels),
                           "references":len(cites), "log_issues":0}
    if args.install:
        TARGET.mkdir(parents=True, exist_ok=True)
        for name in NAMES:
            shutil.copyfile(build/(name+".pdf"), TARGET/(name+".pdf"))
        (ROOT/"receipt.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
    elif not build:
        receipt = json.loads((ROOT/"receipt.json").read_text())
        ensure(report["pdf"] == receipt["pdf"] and report["source"] == receipt["source"],
               "PDFs or sources differ from receipt")
    print(json.dumps(report,ensure_ascii=False,indent=2))


if __name__ == "__main__":
    main()

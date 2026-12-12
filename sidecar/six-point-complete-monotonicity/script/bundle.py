"""Produce a local, deterministic review ZIP without Git data or build directories."""
from __future__ import annotations

import argparse
import gzip
import io
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from stage import HERE, assemble, check, digest

NAMES = [f"{kind}-{lang}" for kind in ("paper", "significance") for lang in ("en", "zh")]


def tex_sources():
    entries = {p.relative_to(HERE).as_posix(): p.read_bytes()
               for p in sorted((HERE / "article").glob("*.tex"))}
    for name in NAMES + ["significance"]:
        file = name + ".tex"
        entries[file] = (HERE / file).read_bytes()
    fmt = (HERE / "format.tex").read_text()
    # Emit only the public amsthm branch, with no dependence on a local style.
    before, marker, remainder = fmt.partition("% The local theorem style")
    check(marker, "The preamble has changed")
    _, marker, after = remainder.partition("}{%\n")
    check(marker, "Missing portable branch")
    fallback, marker, suffix = after.partition("\n}\n\\ifdefined\\ChineseEdition")
    check(marker, "Missing preamble delimiter")
    entries["format.tex"] = (before + fallback + "\n\\ifdefined\\ChineseEdition" + suffix).encode()
    return entries


def portable_sources(entries):
    dest = HERE / "tmp/portable"
    check(dest.resolve() == dest, "Unexpected symlink in test directory")
    dest.mkdir(parents=True, exist_ok=True)
    for name, data in entries.items():
        target = dest / name
        check(target.resolve() == target, name)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    print(f"Prepared {len(entries)} portable TeX files for a local compatibility test")


def build():
    entries = {"tex/" + name: data for name, data in tex_sources().items()}
    for name, data in assemble().items():
        entries["lean/" + name] = data
    for name in NAMES:
        filename = name + ".pdf"
        pdf = (HERE / "output/pdf" / filename).read_bytes()
        check(pdf == (HERE / ".aux" / filename).read_bytes(), f"Stale PDF {filename}")
        entries["pdf/" + filename] = pdf
    entries["README.md"] = (HERE / "script/README.md.in").read_bytes()
    for name in ("verification.md", "receipt.json"):
        entries[name] = (HERE / name).read_bytes()
    for path, data in entries.items():
        check(not Path(path).is_absolute() and ".." not in Path(path).parts, path)
        if not path.endswith(".pdf"):
            if path.endswith(".gz"):
                data = gzip.decompress(data)
            check(not re.search(rb"/Users/|/home/|/private/|\.codex\d*|hc send|file:/{2,}|"
                                rb"yurie-thm|\\input\{\.{2}/|\.synctex", data), path)
    entries["SHA256SUMS"] = "".join(f"{digest(entries[k])}  {k}\n" for k in sorted(entries)).encode()
    stream = io.BytesIO()
    with ZipFile(stream, "w", compression=ZIP_DEFLATED) as out:
        for name, data in sorted(entries.items()):
            info = ZipInfo(name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            out.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=9)
    stream.seek(0)
    with ZipFile(stream, "r") as test:
        check(test.testzip() is None and set(test.namelist()) == set(entries), "ZIP inventory mismatch")
        for name, data in entries.items():
            check(test.read(name) == data, name)
    target = HERE / "output/review.zip"
    check(target.resolve() == target, "Unexpected symlink in ZIP path")
    target.write_bytes(stream.getvalue())
    print(f"Checked {len(entries)} files, {len(NAMES)} review PDFs")
    print(f"{digest(target.read_bytes())}  output/review.zip")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--test-tex", action="store_true",
                        help="stage only the neutral TeX tree under tmp/portable")
    if parser.parse_args().test_tex:
        portable_sources(tex_sources())
    else:
        build()

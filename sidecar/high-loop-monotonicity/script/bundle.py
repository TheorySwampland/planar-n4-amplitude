"""Check the review manifest or assemble a deterministic local ZIP from it.

Only the files explicitly listed in SHA256SUMS and the manifest itself enter the
archive. Extra downloads, build products and repository files are never added.
"""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path, PurePosixPath
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo
import re

ROOT = Path(__file__).resolve().parents[1]
NAME = "high-loop-monotonicity"
MANIFEST = ROOT / "SHA256SUMS"


def payload():
    files = {}
    for line in MANIFEST.read_text(encoding="utf8").splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  ([A-Za-z0-9._/-]+)",line)
        if not match:
            raise ValueError("Invalid manifest line")
        digest, rel = match.groups()
        p = PurePosixPath(rel)
        if (p.is_absolute() or str(p) != rel or ".." in p.parts or rel in files or
                any(s.startswith(".") for s in p.parts) or p.suffix in {".m", ".zip", ".log"}):
            raise ValueError("Unsafe or repeated manifest entry: "+rel)
        f = ROOT/p
        if f.resolve() != f or not f.is_file():
            raise ValueError("Missing or linked file: "+rel)
        b = f.read_bytes()
        if sha256(b).hexdigest() != digest:
            raise ValueError("Changed file: "+rel)
        files[rel] = b
    expected = {f"output/pdf/{title}-{lang}.pdf" for title in ("paper","significance")
                for lang in ("zh","en")}
    if {k for k in files if k.endswith(".pdf")} != expected:
        raise ValueError("Four separate PDFs are required")
    for key in ["certificate/fifth/face.tree","certificate/fifth/bulk.tree",
                "certificate/bulk/verification.txt","certificate/check.py",
                "certificate/work/four-loop-face/certificate-engine/certificate-coefficient.jsonl",
                "MAP.md","NOTICE.md","priority.md","reproduction.md","README.md","script/bundle.py"]:
        if key not in files:
            raise ValueError("Required evidence missing: "+key)
    print(len(files),"SHA-256 checks passed")
    files[MANIFEST.name] = MANIFEST.read_bytes()
    return files


def archive(files):
    dest = ROOT/"output"/"review.zip"
    with ZipFile(dest, "w", compression=ZIP_DEFLATED, compresslevel=7) as out:
        for path,data in sorted(files.items()):
            item = ZipInfo(NAME+"/"+path,date_time=(1980,1,1,0,0,0))
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            out.writestr(item, data, compress_type=ZIP_DEFLATED, compresslevel=7)
    with ZipFile(dest) as z:
        if z.namelist() != [NAME+"/"+key for key in sorted(files)]:
            raise ValueError("Archive entries differ from manifest")
        for path,data in files.items():
            if z.read(NAME+"/"+path) != data:
                raise ValueError("Archive round trip failed: "+path)
    print(len(files),"files in output/review.zip",sha256(dest.read_bytes()).hexdigest())


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--create",action="store_true",help="write output/review.zip locally")
    args = cli.parse_args()
    files = payload()
    if args.create:
        archive(files)

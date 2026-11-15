#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Prepare exact rational HPL coefficient data for the bulk-line remainder."""

from pathlib import Path
import hashlib
import json

import sympy as sp

BASE = Path(__file__).resolve().parent
SOURCE = BASE/"hpl.json"
data = json.loads(SOURCE.read_text())
words = sorted({row["word"][j:] for row in data["expression"]
                for j in range(len(row["word"])+1)},key=lambda word:(len(word),word))
index = {word:i for i,word in enumerate(words)}
symbols = sp.symbols("z2 z3 z5 z7")


def polynomial(expression):
    return [(int(c.p),int(c.q),powers)
            for powers,c in sp.Poly(sp.sympify(expression),*symbols).terms() if c]


lines = [str(len(words))]
assert words[0]==""
for word in words[1:]:
    lines.append(f"{word[0]} {index[word[1:]]}")
lines.append(str(len(data["expression"])))
for row in data["expression"]:
    terms = polynomial(row["coefficient"])
    lines.append(f"{row['power']} {index[row['word']]} {len(terms)}")
    for numerator,denominator,powers in terms:
        lines.append(" ".join(map(str,(numerator,denominator,*powers))))
terms = polynomial(data["first_bulk_coefficient_c111"])
lines.append(str(len(terms)))
for numerator,denominator,powers in terms:
    lines.append(" ".join(map(str,(numerator,denominator,*powers))))
output = "\n".join(lines)+"\n"
(BASE/"certificate-data.txt").write_text(output)
manifest = {
    "source_sha256":hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
    "data_sha256":hashlib.sha256(output.encode()).hexdigest(),
    "word_count":len(words),"expression_term_count":len(data["expression"]),
    "word":words,
    "recurrence":"a_0w[n]=a_w[n]/n; a_1w[n]=sum_(k<n)a_w[k]/n",
    "target":"c_(1,1,n)=sum_(p,w) A_pw * a_w[n+2-p]",
    "reference_c111":data["first_bulk_coefficient_c111"],
    "scope":"Exact data only; no finite range evaluated by this script",
}
(BASE/"certificate-manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")
print(json.dumps({key:value for key,value in manifest.items() if key!="word"},indent=2))

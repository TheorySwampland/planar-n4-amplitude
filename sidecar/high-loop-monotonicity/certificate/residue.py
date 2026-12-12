"""Read only the pinned Steinmann data needed for the two amplitudes."""
import hashlib
import re
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path

HERE = Path(__file__).resolve().parent
INPUT = HERE / "work"
STEIN = "hexagon_coproducts_5loops.m"
SHA = {STEIN: "337fa11cb69400d82eafcd3318086198e6da4b151fdfcf7eb90e6aa6e1454b72"}


def read(name, folder):
    assert name == STEIN
    raw = folder / name
    if not raw.is_file():
        raw = INPUT / name
    data = raw.read_bytes()
    if hashlib.sha256(data).hexdigest() != SHA[name]:
        raise ValueError(f"Source hash mismatch for {name}")
    return data.decode("latin1").replace("\\\r\n", "").replace("\\\n", "")


def nonzero(d):
    return {k: v for k, v in d.items() if v}


# Parse the tiny exact arithmetic subset in the source .m files.
# A monomial represents (numerator/denominator) * g[row] * basis[column].
# Column < 0 encodes YO. A zero index denotes an absent factor.
TOKEN = re.compile(r"g\[(\d+)\]|(G|YE|YO)\[(\d+),\s*(\d+)\]|(\d+)|\S")


def parse(text, weight):
    tokens = TOKEN.finditer(text)
    token = next(tokens, None)

    def take():
        nonlocal token
        t = token
        token = next(tokens, None)
        return t

    def factor():
        t = take()
        if t[1]:
            return [(1, 1, int(t[1]), 0)]
        if t[2]:
            assert int(t[3]) == weight
            return [(1, 1, 0, int(t[4]) * (-1 if t[2] == "YO" else 1))]
        if t[5]:
            return [(int(t[5]), 1, 0, 0)]
        if t[0] == "(":
            out = summation()
            assert take()[0] == ")"
            return out
        raise ValueError(text[t.start():t.start() + 75])

    def summation():
        out = []
        while True:
            sign = 1
            if token[0] in ("+", "-"):
                if take()[0] == "-":
                    sign = -1
            terms = factor()
            while token and token[0] in ("*", "/"):
                op = take()[0]
                rhs = factor()
                if op == "/":
                    (d, unit, row, col), = rhs
                    assert d and (unit, row, col) == (1, 0, 0)
                    terms = [(a, b*d, r, c) for a, b, r, c in terms]
                else:
                    prod = []
                    for a, b, r, c in terms:
                        for h, k, t, j in rhs:
                            assert not (r and t) and not (c and j)
                            prod.append((a*h, b*k, r or t, c or j))
                    terms = prod
            if sign == -1:
                terms = [(-a, b, r, c) for a, b, r, c in terms]
            out.extend(terms)
            if token is None or token[0] not in ("+", "-"):
                return out

    result = summation()
    assert token is None
    return result


class Tables:
    def __init__(self, text):
        self.text = text
        tags = list(re.finditer(r"(?m)^(\w+(?:\[[^]\r\n]+\])?)\s*=\s*", text))
        self.pos = {}
        for i, m in enumerate(tags):
            name = m[1].replace(" ", "")
            end = tags[i+1].start() if i+1 < len(tags) else len(text)
            assert name not in self.pos
            self.pos[name] = m.end(), end

    def __getitem__(self, name):
        start, end = self.pos[name]
        return self.text[start:end].split("(*", 1)[0].strip()

    def row(self, name, weight):
        result = defaultdict(Q)
        for n, d, r, c in parse(self[name], weight):
            assert not r and (c or not n)
            if n:
                result[c] += Q(n, d)
        return nonzero(result)


def amplitude(tables, loop, old, aux):
    """Signed rows in the coupling a = 2 g^2."""
    assert old and aux is None and 1 <= loop <= 5
    row = tables.row(f"euvw[{loop}]", 2*loop)
    return {j: Q(-1, 2)**loop * x for j, x in nonzero(row).items()}

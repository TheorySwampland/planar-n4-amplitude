"""Exact local test of primary multi-final-entry relations on binary symbols.

This tests all ancillary relations through eight final entries without building
a global symbol space. No antipodal relation is imposed.
"""

from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import argparse
import ast
import itertools
import json
import re
import urllib.request


SOURCE_URL = "https://erda.ku.dk/archives/874be2d2291aa46036b36a4e75054567/FFmultifinalentry.txt"
BRANCH = (("a", "ef"), ("b", "df"), ("c", "de"))


def add(a, b, factor=1):
    out = a.copy()
    for word, coefficient in b.items():
        out[word] = out.get(word, Fraction()) + factor * coefficient
    return {word: coefficient for word, coefficient in out.items() if coefficient}


def linear_expression(node):
    if isinstance(node, ast.Expression):
        return linear_expression(node.body)
    if isinstance(node, ast.Name):
        assert re.fullmatch(r"E[a-f]+", node.id)
        return {node.id[1:]: Fraction(1)}
    if isinstance(node, ast.Constant):
        assert isinstance(node.value, int)
        return {"": Fraction(node.value)} if node.value else {}
    if isinstance(node, ast.UnaryOp):
        assert isinstance(node.op, (ast.UAdd, ast.USub))
        sign = -1 if isinstance(node.op, ast.USub) else 1
        return {word: sign * coefficient for word, coefficient in linear_expression(node.operand).items()}
    assert isinstance(node, ast.BinOp)
    left, right = linear_expression(node.left), linear_expression(node.right)
    if isinstance(node.op, ast.Add):
        return add(left, right)
    if isinstance(node.op, ast.Sub):
        return add(left, right, -1)
    if isinstance(node.op, ast.Mult):
        assert set(left) <= {""} or set(right) <= {""}
        if set(left) <= {""}:
            return {word: left.get("", 0) * coefficient for word, coefficient in right.items()}
        return {word: right.get("", 0) * coefficient for word, coefficient in left.items()}
    assert isinstance(node.op, ast.Div) and set(right) == {""}
    return {word: coefficient / right[""] for word, coefficient in left.items()}


def parse_relation(raw):
    text = re.sub(r"#[^\n]*", "", raw)
    relation = {}
    for name, block in re.findall(r"(\w+rels\d+)\s*:=\s*\[(.*?)\]\s*:", text, re.S):
        block = re.sub(r"\s+", "", block).replace(chr(92), "")
        block = re.sub(r"E\(([a-f,]+)\)", lambda match: "E" + match[1].replace(",", ""), block)
        rows = []
        for equation in block.split(","):
            left, right = equation.split("=")
            parsed = linear_expression(ast.parse(left + "-(" + right + ")", mode="eval"))
            assert "" not in parsed
            lengths = {len(word) for word in parsed}
            assert len(lengths) == 1
            rows.append(parsed)
        weight = next(iter(lengths))
        assert len(rows) == int(re.search(r"(\d+)$", name)[1])
        relation[weight] = rows
    assert {weight: len(rows) for weight, rows in relation.items()} == {
        1: 3, 2: 12, 3: 24, 4: 48, 5: 99, 6: 185, 7: 355, 8: 651,
    }
    return relation


def project(row, ordinary, terminal):
    out = defaultdict(Fraction)
    for word, coefficient in row.items():
        if all(letter == ordinary or letter in terminal for letter in word):
            pattern = "".join("A" if letter == ordinary else "T" for letter in word)
            if pattern.endswith("T") and "TT" not in pattern:
                out[pattern] += coefficient
    return {pattern: coefficient for pattern, coefficient in out.items() if coefficient}


def evaluate(functional, vector):
    return sum(coefficient * vector.get(pattern, 0) for pattern, coefficient in functional.items())


def alternating_suffix(fixed, optional):
    out = {}
    for bits in itertools.product((0, 1), repeat=len(optional)):
        positions = set(fixed) | {position for position, bit in zip(optional, bits) if bit}
        pattern = "".join("T" if position in positions else "A" for position in range(1, 9))
        out[pattern] = (-1) ** sum(bits)
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path)
    args = parser.parse_args()
    raw = args.source.read_bytes() if args.source else urllib.request.urlopen(SOURCE_URL).read()
    relation = parse_relation(raw.decode())
    expected = {
        "AATAATAT": Fraction(1), "AATATAAT": Fraction(-1),
        "ATAAATAT": Fraction(-1), "ATATAAAT": Fraction(1),
        "TAAATAAT": Fraction(1), "TAATAAAT": Fraction(-1),
    }
    projected_count = {}
    for ordinary, terminal in BRANCH:
        projected_count[ordinary] = {}
        for weight, rows in relation.items():
            projected = [project(row, ordinary, terminal) for row in rows]
            nonzero = [row for row in projected if row]
            projected_count[ordinary][weight] = len(nonzero)
            if weight < 8:
                assert not nonzero
            else:
                for row in nonzero:
                    scale = row[min(row)]
                    assert {pattern: coefficient / scale for pattern, coefficient in row.items()} == expected

    # For P=1 the complete eight-letter cube has T fixed at 2,8.
    # For every P>=2 its last eight slots have precisely this stable optional
    # pattern; all earlier slots factor from any suffix contraction.
    cube_one = alternating_suffix((2, 8), (4, 6))
    stable_cube_suffix = alternating_suffix((8,), (2, 4, 6))
    assert evaluate(expected, cube_one) == 0
    assert evaluate(expected, stable_cube_suffix) == 0
    rectangle = {"ATATAAAT": 1, "ATAATAAT": -1, "AAATAAAT": -1, "AAAATAAT": 1}
    rectangle_residual = [
        sum(evaluate(project(row, ordinary, terminal), rectangle) for ordinary, terminal in BRANCH)
        for row in relation[8]
    ]
    assert sum(bool(value) for value in rectangle_residual) == 210
    assert rectangle_residual[0] == Fraction(497, 4)
    record = {
        "scope": "Primary empirical suffix relations through eight final entries, contracted locally; no antipodality imposed",
        "source_url": SOURCE_URL,
        "source_sha256": sha256(raw).hexdigest(),
        "source_bytes": len(raw),
        "source_relation_count": {weight: len(rows) for weight, rows in relation.items()},
        "projected_nonzero_relation_count": projected_count,
        "binary_suffix_rank": {weight: int(weight == 8) for weight in relation},
        "unique_weight_eight_binary_relation": {pattern: str(coefficient) for pattern, coefficient in expected.items()},
        "cube": {"P0": "weight four; all applicable relations vanish", "P1_residual": 0,
                 "P_ge_2_stable_suffix": "A(A-T)A(A-T)A(A-T)AT", "P_ge_2_residual": 0},
        "weight_eight_rectangle": {"failed_octuple_relations": 210, "first_residual": "497/4"},
        "qualification": "Cube suffix survival does not imply physicality: the original family fails the independent recursive branch-cut condition already in its weight-two prefix.",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record, indent=2) + "\n")
    print({"relations": sum(map(len, relation.values())), "cube_all_P_suffix_residual": 0,
           "rectangle_failed_octuple_relations": 210})


if __name__ == "__main__":
    main()

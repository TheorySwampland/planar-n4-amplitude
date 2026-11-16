"""Fast exact sparse parser for primary Maple C-space linear tables.

No full symbol is expanded. Matrix rows label C(w,j), columns label s[i].
The compact parser handles the flat linear form used by the ancillary data;
a small recursive arithmetic parser covers grouped scalar linear expressions.
"""

from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import argparse
import gzip
import hashlib
import json
import pickle
import re
import resource
import time


TERM = re.compile(r"([+-]?)(?:(\d+)(?:/(\d+))?\*)?s\[(\d+)\]")
CFUN = re.compile(r"C\((\d+),(\d+)\)")
TOKEN = re.compile(r"s\[\d+\]|\d+|[()+*/-]")
POLY_TOKEN = re.compile(r"C\(\d+,\d+\)|s\[\d+\]|\d+|[()+*/-]")


def scale(value, coefficient):
    if isinstance(value, dict):
        return {i: coefficient*c for i, c in value.items() if coefficient*c}
    return coefficient*value


def plus(left, right):
    if not isinstance(left, dict) and not isinstance(right, dict):
        return left+right
    if not isinstance(left, dict):
        left = {0: left} if left else {}
    if not isinstance(right, dict):
        right = {0: right} if right else {}
    for i, coefficient in right.items():
        left[i] = left.get(i, 0)+coefficient
        if not left[i]:
            del left[i]
    return left


class LinearArithmetic:
    def __init__(self, expression):
        self.tokens = TOKEN.findall(expression)
        if "".join(self.tokens) != expression:
            raise ValueError("Unsupported token in linear coefficient")
        self.index = 0

    def atom(self):
        token = self.tokens[self.index]
        self.index += 1
        if token in ("+", "-"):
            return scale(self.atom(), 1 if token == "+" else -1)
        if token == "(":
            value = self.expression()
            if self.tokens[self.index] != ")":
                raise ValueError("Unclosed linear coefficient")
            self.index += 1
            return value
        if token.startswith("s["):
            return {int(token[2:-1]): 1}
        return int(token)

    def product(self):
        left = self.atom()
        while self.index < len(self.tokens) and self.tokens[self.index] in ("*", "/"):
            operator = self.tokens[self.index]
            self.index += 1
            right = self.atom()
            if operator == "/":
                if isinstance(right, dict):
                    raise ValueError("Division by a variable")
                left = scale(left, Fraction(1, right))
            elif isinstance(left, dict) and isinstance(right, dict):
                raise ValueError("Nonlinear s coefficient")
            elif isinstance(left, dict):
                left = scale(left, right)
            else:
                left = scale(right, left)
        return left

    def expression(self):
        left = self.product()
        while self.index < len(self.tokens) and self.tokens[self.index] in ("+", "-"):
            operator = self.tokens[self.index]
            self.index += 1
            right = self.product()
            left = plus(left, right if operator == "+" else scale(right, -1))
        return left

    def parse(self):
        result = self.expression()
        if self.index != len(self.tokens):
            raise ValueError("Unparsed linear suffix")
        if not isinstance(result, dict) or 0 in result:
            raise ValueError("Coefficient is not homogeneous linear in s")
        return result


class BilinearArithmetic(LinearArithmetic):
    """Small fallback for a factored term such as s[7]*(C(1,2)+C(1,3))."""
    def __init__(self, expression):
        self.tokens = POLY_TOKEN.findall(expression)
        if "".join(self.tokens) != expression:
            raise ValueError("Unsupported token in bilinear expression")
        self.index = 0

    def atom(self):
        token = self.tokens[self.index]
        self.index += 1
        if token in ("+", "-"):
            return scale(self.atom(), 1 if token == "+" else -1)
        if token == "(":
            value = self.expression()
            if self.tokens[self.index] != ")":
                raise ValueError("Unclosed bilinear term")
            self.index += 1
            return value
        if token.startswith("s["):
            return {(0, int(token[2:-1])): 1}
        if token.startswith("C("):
            return {(int(token.split(",")[1][:-1]), 0): 1}
        return {(0, 0): int(token)}

    def product(self):
        left = self.atom()
        while self.index < len(self.tokens) and self.tokens[self.index] in ("*", "/"):
            operator = self.tokens[self.index]
            self.index += 1
            right = self.atom()
            if operator == "/":
                if set(right) != {(0, 0)}:
                    raise ValueError("Division by a variable")
                left = scale(left, Fraction(1, right[(0, 0)]))
                continue
            result = {}
            for (row1, col1), a in left.items():
                for (row2, col2), b in right.items():
                    if row1 and row2 or col1 and col2:
                        raise ValueError("Nonlinear C or s factor")
                    key = (row1 or row2, col1 or col2)
                    result[key] = result.get(key, 0)+a*b
            left = result
        return left

    def parse(self):
        result = self.expression()
        if self.index != len(self.tokens):
            raise ValueError("Unparsed bilinear suffix")
        if any(not row or not column for row, column in result):
            raise ValueError("Expected bilinear C-times-s expression")
        return result


def parse_linear(expression):
    """Parse an exact homogeneous linear expression in the s[i] variables."""
    def outer_group(value):
        if not value.startswith("(") or not value.endswith(")"):
            return False
        depth = 0
        for i, char in enumerate(value):
            depth += (char == "(")-(char == ")")
            if depth == 0:
                return i == len(value)-1
        return False

    global_sign = 1
    if expression.startswith("+"):
        expression = expression[1:]
    elif expression.startswith("-(") and outer_group(expression[1:]):
        global_sign = -1
        expression = expression[1:]
    if outer_group(expression):
        expression = expression[1:-1]
    result = {}
    position = 0
    while position < len(expression):
        match = TERM.match(expression, position)
        if match is None or position and not match[1]:
            # Restore the possible outer sign for grouped coefficients.
            fallback = LinearArithmetic(expression).parse()
            return scale(fallback, global_sign)
        sign, numerator, denominator, column = match.groups()
        numerator = int(numerator or 1)
        denominator = int(denominator or 1)
        coefficient = (numerator if denominator == 1
                       else Fraction(numerator, denominator))
        if sign == "-":
            coefficient = -coefficient
        coefficient *= global_sign
        index = int(column)
        result[index] = result.get(index, 0)+coefficient
        if not result[index]:
            del result[index]
        position = match.end()
    return result


def compact_source(path):
    path = Path(path)
    raw = (gzip.open(path, "rt").read() if path.suffix == ".gz"
           else path.read_text())
    raw = re.sub(r"(?m)#.*$", "", raw)
    return raw.translate({ord(c): None for c in " \t\r\n\\"})


def top_terms(expression):
    depth = 0
    start = 0
    for position, char in enumerate(expression):
        if char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
        elif (char in "+-" and depth == 0 and position > start
              and expression[position-1] not in "+-*/"):
            yield expression[start:position]
            start = position
    if depth:
        raise ValueError("Unclosed table expression")
    yield expression[start:]


def parse_matrix(expression, weight=None):
    if expression == "0":
        return {}
    if weight == 0:
        return {1: parse_linear(expression)}
    matrix = {}
    seen_weight = None
    for term in top_terms(expression):
        factors = list(CFUN.finditer(term))
        if not factors:
            raise ValueError("Table term has no C factor")
        for match in factors:
            row_weight, row = map(int, match.groups())
            if weight is not None and row_weight != weight:
                raise ValueError("Unexpected C weight")
            if seen_weight is None:
                seen_weight = row_weight
            elif row_weight != seen_weight:
                raise ValueError("Mixed C weights")
        match = factors[0]
        prefix = term[:match.start()]
        if len(factors) == 1 and match.end() == len(term) and prefix.endswith("*"):
            row = int(match[2])
            coefficient = parse_linear(prefix[:-1])
            if row in matrix:
                plus(matrix[row], coefficient)
            else:
                matrix[row] = coefficient
        else:
            for (row, column), value in BilinearArithmetic(term).parse().items():
                matrix.setdefault(row, {})
                matrix[row][column] = matrix[row].get(column, 0)+value
    if not matrix:
        raise ValueError("Empty C matrix")
    return {row: {col: value for col, value in columns.items() if value}
            for row, columns in matrix.items()}


def load_tables(path, names, progress=False):
    data = compact_source(path)
    output = {}
    for name in names:
        start = data.find(name+":=")
        if start < 0:
            raise KeyError(name)
        start += len(name)+2
        end = data.find(":", start)
        if end < 0:
            raise ValueError(f"Missing terminator for {name}")
        match = re.fullmatch(r"MC[1-6]_(\d+)", name)
        expected_weight = int(match[1])-1 if match else None
        output[name] = parse_matrix(data[start:end], expected_weight)
        if progress:
            print(name, "rows", len(output[name]), "entries",
                  sum(len(row) for row in output[name].values()), flush=True)
    return output


def validate_small(source, record_path):
    tables = load_tables(source, [f"MC{last}_{w}" for w in (2, 4)
                                 for last in range(1, 7)])
    record = json.loads(Path(record_path).read_text())["symbol_basis"]
    alphabet = "abcdef"
    for weight in (2, 4):
        previous = {
            int(i): {tuple(alphabet.index(a) for a in word): Fraction(c)
                     for word, c in tensor}
            for i, tensor in record[str(weight-1)].items()
        }
        reconstructed = defaultdict(lambda: defaultdict(Fraction))
        for last in range(1, 7):
            for row, columns in tables[f"MC{last}_{weight}"].items():
                for column, coefficient in columns.items():
                    for word, value in previous.get(row, {}).items():
                        reconstructed[column][word+(last-1,)] += coefficient*value
        actual = {i: {w: c for w, c in tensor.items() if c}
                  for i, tensor in reconstructed.items()}
        actual = {i: tensor for i, tensor in actual.items() if tensor}
        expected = {
            int(i): {tuple(alphabet.index(a) for a in word): Fraction(c)
                     for word, c in tensor}
            for i, tensor in record[str(weight)].items()
        }
        assert actual == expected, weight
    # Exercise grouped arithmetic independently of the flat-source fast path.
    assert parse_linear("(2*(s[1]-3*s[2])+s[3]/2)/3") == {
        1: Fraction(2, 3), 2: -2, 3: Fraction(1, 6)}
    assert parse_linear("-(s[1])+s[2]") == {1: -1, 2: 1}
    assert parse_linear("(s[1])+(s[2])") == {1: 1, 2: 1}
    return {"weights": [2, 4], "exact_saved_SymPy_symbol_match": True}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", default="/tmp/boundary-Ccop8.txt")
    parser.add_argument("--small-source", default="/tmp/boundary-Cfns.txt")
    parser.add_argument("--cache", default="/tmp/boundary-C8-table.pkl")
    parser.add_argument("--validate-only", action="store_true")
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    validation = validate_small(args.small_source, here/"boundary-physical-constraint.json")
    print(validation, flush=True)
    if args.validate_only:
        return
    start = time.perf_counter()
    names = [f"MC{last}_8" for last in range(1, 7)] + ["MCcyc8", "MCflip8"]
    tables = load_tables(args.source, names, progress=True)
    with Path(args.cache).open("wb") as stream:
        pickle.dump(tables, stream, protocol=pickle.HIGHEST_PROTOCOL)
    metadata = {
        "source": "https://erda.ku.dk/archives/874be2d2291aa46036b36a4e75054567/Ccop8.txt",
        "source_sha256": hashlib.sha256(Path(args.source).read_bytes()).hexdigest(),
        "scope": "Exact sparse coefficient tables only; no complete weight-eight symbols expanded",
        "row_convention": "C(w,row), column s[column], value exact int or Fraction",
        "validation": validation,
        "table": {name: {
            "rows": len(matrix), "entries": sum(len(row) for row in matrix.values()),
            "max_row": max(matrix),
            "max_column": max(max(row, default=0) for row in matrix.values()),
        } for name, matrix in tables.items()},
        "seconds": time.perf_counter()-start,
        "max_rss_native": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "cache": str(Path(args.cache)),
        "header_qualification": "The source header says 1491, but its actual indices extend through 1495",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(metadata, indent=2)+"\n")
    print(json.dumps(metadata, indent=2), flush=True)


if __name__ == "__main__":
    main()

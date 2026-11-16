"""Exact low-weight normalization bridge for arXiv:1308.2276v2 appendix B."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import types

HERE = Path(__file__).resolve().parent
old_path = HERE / "product-low.py"
prefix = old_path.read_text().partition("\nidentities=[]")[0]
old = types.ModuleType("lower_signature_definitions")
old.__file__ = str(old_path)
exec(compile(prefix, str(old_path), "exec"), old.__dict__)


class Function:
    def __init__(self, signature=None):
        self.signature = signature or {}

    def __add__(self, other):
        if other == 0:
            return self
        return Function(old.add((1, self.signature), (1, other.signature)))

    __radd__ = __add__

    def __neg__(self):
        return Function(old.scale(-1, self.signature))

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        if isinstance(other, Function):
            return Function(old.multiply(self.signature, other.signature))
        return Function(old.scale(Q(other), self.signature))

    __rmul__ = __mul__

    def __truediv__(self, other):
        return self * (1 / Q(other))

    def __pow__(self, exponent):
        return Function(old.product(*([self.signature] * exponent)))


def G(weight, index):
    return Function(old.G(weight, index))


def coproduct_function(entries):
    result = defaultdict(Q)
    for letter, value in entries.items():
        for (word, periods), coefficient in value.signature.items():
            result[((letter,) + word, periods)] += coefficient
    return Function({key: value for key, value in result.items() if value})


variables = ("u", "v", "w")
log = [-G(1, i) for i in range(1, 4)]
phi = G(3, 13)
z2 = Function(old.Z2)
z3 = Function(old.Z3)
z4 = Q(2, 5) * z2**2


@lru_cache(None)
def hword(word, variable):
    if not word:
        return Function({((), (0, 0, 0)): Q(1)})
    if word[0] == 0:
        return coproduct_function({"1-" + variables[variable]: hword(word[1:], variable)})
    return coproduct_function({variables[variable]: -hword(word[1:], variable)})


def H(indices, variable):
    if isinstance(indices, int):
        indices = (indices,)
    word = tuple(letter for index in indices for letter in (0,) * (index - 1) + (1,))
    return hword(word, variable)


def omega(a, b, c):
    assert len({a, b, c}) == 3
    return G(4, {2: 23, 0: 24, 1: 25}[c]) / 2


@lru_cache(None)
def F1(a):
    b, c = (a + 1) % 3, (a + 2) % 3
    def other_y(b, c):
        return -2 * H(3, a) - 2 * H((2, 1), c) + log[c] * (
            H(2, a) - H(2, b) - H(2, c) + 2 * z2) + 2 * z3
    return coproduct_function({
        "1-" + variables[a]: phi,
        "y" + variables[a]: -2 * H(3, a) + 2 * z3,
        "y" + variables[b]: other_y(b, c),
        "y" + variables[c]: other_y(c, b),
    })


def H1(a, b, c):
    def even_piece(a, b, c):
        la, lb, lc = log[a], log[b], log[c]
        return ((omega(b, c, a) + omega(c, a, b)) / 2
            + (H(4, a) + H(4, b)) / 2
            - (H((3, 1), a) - H((3, 1), b)) / 2
            - Q(3, 2) * (H((2, 1, 1), a) + H((2, 1, 1), b))
            - (la + (lc - lb) / 2) * H(3, a) - lb * H(3, b) / 2
            - (lc - lb) * H((2, 1), a) / 2 - lb * H((2, 1), b) / 2
            - (H(2, a)**2 + H(2, b)**2) / 4
            + (la**2 - (lc - lb)**2) * H(2, a) / 4
            - la**2 * (lc - lb)**2 / 8
            - z2 * (H(2, a) + la**2 / 2) + 3 * z4)
    rational = -(F1(a) - F1(c) - (log[a] - log[c]) * phi) / 4
    ya = even_piece(a, b, c) + even_piece(c, b, a)
    return coproduct_function({
        variables[a]: rational, "1-" + variables[a]: -rational,
        variables[c]: -rational, "1-" + variables[c]: rational,
        "y" + variables[a]: ya, "y" + variables[b]: omega(c, a, b),
        "y" + variables[c]: ya,
    })


def J1(a, b, c):
    def ya_piece(a, b, c):
        la, lb, lc = log[a], log[b], log[c]
        return (-omega(c, a, b) - 6 * H(4, a)
            + 2 * H((3, 1), a) - 2 * H((3, 1), b) + 2 * H((2, 1, 1), a)
            + 2 * (2 * la - lc + lb) * H(3, a) + H(2, b)**2 / 2
            + 2 * (lc - lb) * H((2, 1), a)
            - la * (la - 2 * (lc - lb)) * H(2, a)
            - (la - lc)**2 * H(2, b) / 2 - lb * la**3 / 3 + la**2 * lc**2 / 4
            + z2 * (8 * H(2, a) + 2 * H(2, b) + (la - lc)**2 + 4 * la * lb)
            - 14 * z4)
    def ya(a, b, c):
        la, lb, lc = log[a], log[b], log[c]
        return ya_piece(a, b, c) + ya_piece(c, b, a) - (la - lc) * (
            4 * H((2, 1), b) + 2 * lb * H(2, b) - lb * (la - lc)**2 / 3)
    def yb_piece(a, b, c):
        la, lb, lc = log[a], log[b], log[c]
        return (-4 * (H(4, a) - H((3, 1), a) + H((3, 1), b)
            + H((2, 1, 1), a) - la * (H(3, a) - H((2, 1), a)))
            - 2 * la**2 * H(2, a) + (H(2, b) - 2 * la * (la - lc)) * H(2, b)
            - la * lc * ((la - lc)**2 + la * lc / 2) / 3
            + 8 * z2 * (H(2, a) + la**2 / 2) - 8 * z4)
    rational = -F1(a) + F1(c) + (log[a] - log[c]) * phi
    return coproduct_function({
        variables[a]: rational, "1-" + variables[a]: -rational,
        variables[c]: -rational, "1-" + variables[c]: rational,
        "y" + variables[a]: ya(a, b, c),
        "y" + variables[b]: yb_piece(a, b, c) + yb_piece(c, b, a),
        "y" + variables[c]: ya(c, b, a),
    })


def compare(left, right, name):
    residual = (left - right).signature
    if residual:
        print(name, "FAIL", len(residual), list(residual.items())[:4], flush=True)
    else:
        print(name, "EXACT", flush=True)
    return {"name": name, "residual_terms": len(residual)}


def new_seed_scope():
    """Bounded projectors distinguishing the missing appendix primitives."""
    import sympy as sp
    even2 = [(f"G[2,{n}]", old.G(2, n)) for n in (2, 4, 6)]
    even2 += old.power_products(2) + [("zeta2", old.Z2)]
    candidates = [(f"G[5,{n}]", old.G(5, n)) for n in range(49, 55)]
    candidates += [(f"ell{i+1}*G[4,{n}]", old.product(old.logs[i], old.G(4, n)))
                   for i in range(3) for n in (26, 27)]
    candidates += [(f"Phi*({name})", old.product(old.phi, signature))
                   for name, signature in even2]
    rational_letters = {"u", "v", "w", "1-u", "1-v", "1-w"}
    columns = [{(word, period): value for (word, period), value in signature.items()
                if word and word[0] in rational_letters}
               for _, signature in candidates]
    keys = sorted(set().union(*columns))
    matrix = sp.Matrix([[column.get(key, Q(0)) for column in columns] for key in keys])
    kernel = matrix.nullspace()
    qcolumns = [{(word, period): value for (word, period), value in old.G(5, n).items()
                 if len(word) >= 2 and word[0] in {"yu", "yv", "yw"}
                 and word[1] in {"yu", "yv", "yw"}} for n in (52, 53, 54)]
    qkeys = sorted(set().union(*qcolumns))
    qmatrix = sp.Matrix([[column.get(key, Q(0)) for column in qcolumns] for key in qkeys])
    def app_g_y(a):
        b, c = (a + 1) % 3, (a + 2) % 3
        return (-2 * (sum(H((3, 1), i) for i in range(3))
                      - log[c] * H((2, 1), b) - log[b] * H((2, 1), c))
                + (sum(H(2, i) for i in range(3)) + log[b] * log[c])**2 / 2
                - log[b]**2 * log[c]**2 / 2 - 4 * z4)
    app_g = coproduct_function({"y" + variables[a]: app_g_y(a) for a in range(3)})
    witness_word = ("yu", "1-u", "u", "1-u", "u")
    witness = app_g.signature.get((witness_word, (0, 0, 0)), Q(0))
    return {
        "old_odd5_rational_entry_rank": matrix.rank(),
        "old_odd5_rational_entry_kernel": [
            {candidates[i][0]: str(value) for i, value in enumerate(vector) if value}
            for vector in kernel],
        "double_y_rank_on_G552_G553_G554": qmatrix.rank(),
        "appendix_G_symbol_witness": {"word": list(witness_word), "coefficient": str(witness)},
        "K_rational_projector_matrix": [[1, 1, 0], [0, 1, 1], [1, 0, 1]],
        "K_rational_projector_determinant": 2,
    }


if __name__ == "__main__":
    result = []
    appendix_phi = coproduct_function({
        "y" + variables[a]: -sum(H(2, b) for b in range(3))
            - log[(a + 1) % 3] * log[(a + 2) % 3] + 2 * z2
        for a in range(3)
    })
    result.append(compare(appendix_phi, phi, "PhiTilde=G[3,13]"))
    result.append(compare(F1(0) - F1(1) - (log[0] - log[1]) * phi,
                          G(4, 26), "F1u-F1v-log(u/v)*Phi=G[4,26]"))
    result.append(compare(F1(0) - F1(2) - (log[0] - log[2]) * phi,
                          G(4, 27), "F1u-F1w-log(u/w)*Phi=G[4,27]"))
    for a, b, c, p, q, r in ((0, 1, 2, 51, 52, 53),
                             (1, 2, 0, 49, 53, 54),
                             (2, 0, 1, 50, 52, 54)):
        result.append(compare(H1(a, b, c), (G(5, p) - G(5, q) - G(5, r)) / 4,
                              f"H1 orientation {a,b,c}"))
        result.append(compare(J1(a, b, c), G(5, p) - 8 * z2 * phi,
                              f"J1 orientation {a,b,c}"))
    out = {
        "source_sha256": hashlib.sha256(old.SOURCE.read_bytes()).hexdigest(),
        "appendix_sha256": hashlib.sha256((HERE / "source/1308.2276v2/R63.tex").read_bytes()).hexdigest(),
        "method": "Exact coproduct words including all period-valued boundary terms; HPLs have argument 1-u_i.",
        "comparison": result,
        "new_seed_scope": new_seed_scope(),
    }
    (HERE / "full-basis-normalization.json").write_text(json.dumps(out, indent=2) + "\n")
    if any(row["residual_terms"] for row in result):
        raise SystemExit("An asserted normalization identity failed; inspect printed residual")

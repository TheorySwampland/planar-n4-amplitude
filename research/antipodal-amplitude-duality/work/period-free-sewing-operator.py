"""Free-source sewing through relative g^4, as exact Q,X,t identities."""

from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("bfkl", HERE / "bfkl-nnll-symbol-generator.py")
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)
X, Q = b.X, b.Q
add, mul, xp = b.add, b.mul, b.xp


def flow(p, m):
    return b.derivation(p, add((F(1, 2), mul(Q, xp(m), Q)),
                               (-F(1, 2), xp(m + 2))))


def act(p, sequence):
    for m in sequence:
        p = flow(p, m)
    return p


def series_add(*terms):
    out = {}
    for coefficient, series in terms:
        for j, p in series.items():
            out[j] = add((1, out.get(j, {})), (coefficient, p))
    return {j: p for j, p in out.items() if p}


def sides(series, left=0, right=0):
    return {j: mul(xp(left), p, xp(right)) for j, p in series.items()}


def prefactor_one(series):
    return series_add((-F(7, 4), sides(series, 2)),
                      (-F(7, 4), sides(series, 0, 2)),
                      (F(1, 2), sides(series, 1, 1)))


def prefactor_two(series):
    return series_add(
        (F(27, 8), sides(series, 4)), (F(27, 8), sides(series, 0, 4)),
        (-F(1, 2), sides(series, 3, 1)), (-F(1, 2), sides(series, 1, 3)),
        (-F(1, 4), sides(series, 2, 2)),
        (F(1, 2), prefactor_one(prefactor_one(series))))


def shuffle_x(series):
    """M_X=E_X+left X, with E_X Q=QX+t(QXQ-X^3)/2."""
    out = {}
    for j, p in series.items():
        eq0 = mul(Q, X)
        eq1 = add((F(1, 2), mul(Q, X, Q)), (-F(1, 2), xp(3)))
        result = b.derivation(p, eq0)
        for word, coefficient in p.items():
            for i, letter in enumerate(word):
                if letter == "X":
                    inserted = word[:i] + ("X", "X") + word[i + 1:]
                    result = add((1, result), (coefficient, {inserted: F(1)}))
        out[j] = add((1, out.get(j, {})), (1, result), (1, mul(X, p)))
        out[j + 1] = add((1, out.get(j + 1, {})),
                         (1, b.derivation(p, eq1)))
    return {j: p for j, p in out.items() if p}


def anti(series, degree=1):
    return series_add((1, sides(series, degree)),
                      (1, sides(series, 0, degree)))


def serialize(series):
    return {j: [["".join(word), str(c)] for word, c in sorted(p.items())]
            for j, p in series.items()}


def main():
    base = {0: Q}
    # Common-time derivatives act before substituting the energy trajectory.
    t1 = {0: add((-1, act(Q, [0, 0]))), 1: add((-1, flow(Q, 2)))}
    t2 = {
        0: add((F(1, 2), act(Q, [0, 0, 0, 0])),
               (2, act(Q, [0, 2])), (F(1, 2), act(Q, [1, 1]))),
        1: add((1, act(Q, [0, 0, 2])), (2, flow(Q, 4))),
        2: add((F(1, 2), act(Q, [2, 2]))),
    }
    source1 = series_add((1, t1), (1, prefactor_one(base)),
                         (F(1, 2), shuffle_x(anti(base))))
    source2 = series_add(
        (1, t2), (1, prefactor_one(t1)), (1, prefactor_two(base)),
        (F(1, 2), shuffle_x(anti(series_add((1, t1), (1, prefactor_one(base)))))),
        (-F(1, 2), shuffle_x(anti(base, 3))),
        (F(1, 8), shuffle_x(shuffle_x(anti(anti(base))))))
    target1 = {
        0: add((-F(1, 2), act(Q, [0, 0])), (-F(3, 8), b.ad(Q, 2))),
        1: b.energy1(Q),
    }
    target2 = {j: p for j, p in enumerate(b.nnll_polynomial())}
    assert not series_add((1, source1), (-2, target1))
    assert not series_add((1, source2), (-4, target2))
    data = {
        "scope": "All-moment coordinate primitive through relative g^4 from the independent period-free source operator; contour is separate",
        "coupling": "q=g^2, a_BFKL=2q",
        "NLL": {"identity": "P_FF[q]=2 P_BFKL_NLL", "residual": 0},
        "NNLL": {"identity": "P_FF[q^2]=4 W_BFKL_NNLL", "residual": 0},
        "source_q": serialize(source1),
        "source_q_squared": serialize(source2),
        "method": "Exact finite noncommutative Q,X polynomials with external powers of t; no truncation in moment order",
        "qualification": "Physical terminal assumptions and endpoint/contour comparison must accompany the coordinate identity",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(data, indent=2) + "\n")
    print({"NLL_all_moment_residual": 0, "NNLL_all_moment_residual": 0})


if __name__ == "__main__":
    main()

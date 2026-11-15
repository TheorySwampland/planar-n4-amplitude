"""Commuting pure scalar word Hamiltonians and the two-loop energy insertion."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import importlib.util
import json

spec = importlib.util.spec_from_file_location(
    "word", Path(__file__).with_name("ope-word-hamiltonian.py")
)
word = importlib.util.module_from_spec(spec)
spec.loader.exec_module(word)
add, concat = word.add, word.concat
U, B, S, X = word.U, word.B, word.S, word.X
ONE = {(): F(1)}


def power(tensor, n):
    result = ONE
    for _ in range(n):
        result = concat(result, tensor)
    return result


def derive(tensor, m):
    result = defaultdict(F)
    tail = power(X, m)
    for w, c in tensor.items():
        for j, letter in enumerate(w):
            for x, a in tail.items():
                result[w[:j + 1] + (1 - letter,) + x + w[j + 1:]] += c*a
    return {w: c for w, c in result.items() if c}


def hamiltonian(tensor, m):
    return add((1, derive(tensor, m)),
               (F(1, 2), concat(concat(S, power(X, m)), tensor)))


def covariant(tensor, m):
    sx = concat(S, power(X, m))
    return add((1, derive(tensor, m)), (F(1, 2), concat(sx, tensor)),
               (-F(1, 2), concat(tensor, sx)))


def shuffle_x(tensor):
    result = defaultdict(F)
    for w, c in tensor.items():
        for j in range(len(w) + 1):
            for x, a in X.items():
                result[w[:j] + x + w[j:]] += a*c
    return {w: c for w, c in result.items() if c}


def main():
    record = []
    for m in range(5):
        assert not covariant(X, m)
        assert covariant(S, m) == add(
            (F(1, 2), concat(concat(S, power(X, m)), S)),
            (-F(1, 2), power(X, m + 2))
        )
        checks = 0
        for n in range(4):
            for w in product((0, 1), repeat=n):
                a = {w: F(1)}
                lhs = add((1, shuffle_x(hamiltonian(a, m))),
                          (-1, hamiltonian(shuffle_x(a), m)))
                assert lhs == add((m + 1, hamiltonian(a, m + 1)))
                checks += 1
        record.append({"m": m, "commutator_word_checks": checks})
    for m in range(3):
        for n in range(3):
            for w in ((), (0,), (1,), (0, 1), (1, 0, 0)):
                a = {w: F(1)}
                assert hamiltonian(hamiltonian(a, n), m) == hamiltonian(
                    hamiltonian(a, m), n)
                assert covariant(covariant(a, n), m) == covariant(
                    covariant(a, m), n)
    data = {
        "scope": "Highest-length pure scalar HPL coefficient algebra; rational prefactor and physical contour corrections are separate",
        "alphabet": {"U": "log(u)", "B": "log(1-u)", "X": "B-U=2 sigma", "S": "U+B"},
        "D_m": {"U": "U B X^m", "B": "B U X^m"},
        "L_m": "D_m+left(S X^m)/2",
        "commutator": "[shuffle_X,L_m]=(m+1)L_(m+1)",
        "covariant": "nabla_m=D_m+ad_(S X^m)/2",
        "nabla_m_X": "0",
        "nabla_m_S": "(S X^m S-X^(m+2))/2",
        "commuting": "[L_m,L_n]=[nabla_m,nabla_n]=0",
        "Theta": "sum_m t_m X^(m+1)",
        "A_inverse": "cosh(Theta/2)-S sinh(Theta/2)/X",
        "G": "S cosh(Theta/2)-X sinh(Theta/2)",
        "Q": "A G",
        "Q_flow": "partial_(t_m) Q=(Q X^m Q-X^(m+2))/2",
        "spectral_L2": "[psi_2(s+i r)+psi_2(s-i r)]/4 at s=1/2, at highest length",
        "energy": "H1=-(pi^2/3)H0-L2-3 zeta3; H1_top=-L2",
        "energy_time": "Theta=t X-g^2 t X^3",
        "finite_checks": record,
        "proof": "All-order algebraic proof in ope-word-hierarchy.md; finite records check implementation only",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()

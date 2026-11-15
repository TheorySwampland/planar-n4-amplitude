"""Parse real Mathematica InputForm numbers without discarding their exponent."""

import re

from mpmath import mp


_NUMBER = re.compile(
    r"(?P<mantissa>[+-]?(?:\d+(?:\.\d*)?|\.\d+))"
    r"(?:`{1,2}(?:[+-]?(?:\d+(?:\.\d*)?|\.\d+))?)?"
    r"(?:(?:\*\^|[eE])(?P<exponent>[+-]?\d+))?"
)


def mathematica_real(value):
    """Return an mpf; precision/accuracy metadata is ignored, exponent retained."""
    match = _NUMBER.fullmatch(value.strip())
    if match is None:
        raise ValueError(f"Unsupported Mathematica real-number format: {value!r}")
    exponent = match.group("exponent")
    decimal = match.group("mantissa")+("e"+exponent if exponent else "")
    return mp.mpf(decimal)

"""Separate prime supports of positive integers without factoring them."""

from math import gcd
from operator import index


def _positive(value):
    if isinstance(value, bool):
        raise TypeError("expected an integer, not bool")
    value = index(value)
    if value < 1:
        raise ValueError("inputs must be positive")
    return value


def _saturate(value, residue):
    shared = gcd(value, residue)
    while True:
        larger = gcd(value, shared * shared)
        if larger == shared:
            return shared, value // shared
        shared = larger


def split(value, base):
    """Return (supported part, coprime part) of value relative to base."""
    return _saturate(_positive(value), _positive(base))


def split_many(values, bases):
    """Split every value relative to the union of the bases' prime supports.

    Inputs may be one-shot iterables. Output is a list of integer pairs in
    input order. The product of bases is never materialized.
    """
    levels = [[_positive(v) for v in values]]
    while len(levels[-1]) > 1:
        row = levels[-1]
        levels.append([row[i] * row[i + 1] if i + 1 < len(row) else row[i]
                       for i in range(0, len(row), 2)])
    modulus = levels[-1][0] if levels[-1] else 1
    residue = 1 % modulus
    for b in bases:
        residue = residue * (_positive(b) % modulus) % modulus
    if not levels[0]:
        return []
    residues = [residue]
    for row in reversed(levels[:-1]):
        residues = [residues[i // 2] % value for i, value in enumerate(row)]
    return [_saturate(x, r) for x, r in zip(levels[0], residues)]

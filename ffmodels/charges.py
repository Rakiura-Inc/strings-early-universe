"""Charge vectors: every right-moving charge of a given length that a sector allows.

In a sector with boundary vector V, each complex fermion's charge is V/2 plus a whole number.
A massless gauge boson needs right-moving charges whose squares add up to 2. This module lists
every such vector, so a notebook can then test each one against the GSO projection.
"""

from __future__ import annotations

import math
from fractions import Fraction

import numpy as np

DENOMINATOR_LIMIT = 1000  # basis vector entries are simple fractions such as 1, 1/2 or 2/3


def _exact(x: float) -> Fraction:
    return Fraction(x).limit_denominator(DENOMINATOR_LIMIT)


def right_moving(sector, length: float = 2) -> np.ndarray:
    """Every charge vector Q = sector/2 + whole numbers with Q.Q == length, one per row.

    `sector` is the right-moving part of a sector's boundary vector, entries in (-1, 1].
    """
    target = _exact(length)
    reach = math.sqrt(length)
    choices = []  # for each fermion, the charges it can carry without overshooting the length
    for entry in sector:
        half = _exact(entry) / 2
        low, high = math.floor(-reach - half), math.ceil(reach - half)
        choices.append([half + n for n in range(low, high + 1) if (half + n) ** 2 <= target])

    found = []

    def extend(prefix: list, left: Fraction) -> None:
        position = len(prefix)
        if position == len(choices):
            if left == 0:
                found.append([float(q) for q in prefix])
            return
        for q in choices[position]:
            if q * q <= left:
                extend([*prefix, q], left - q * q)

    extend([], target)
    return np.array(found, dtype=float).reshape(-1, len(choices))

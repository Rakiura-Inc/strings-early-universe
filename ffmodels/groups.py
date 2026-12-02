"""Split a set of gauge roots into the simple groups they belong to.

The roots of a gauge group made of several factors, such as E8 x SO(28), fall into families:
every root of one factor is at right angles to every root of the others. So two roots are in the
same family when a chain of roots joins them, each with a non-zero dot product with the next.
"""

from __future__ import annotations

import numpy as np


def families(roots) -> list[np.ndarray]:
    """The roots grouped into families, largest family first. Each family is an array, one root per row."""
    roots = np.asarray(roots, dtype=float)
    touching = ~np.isclose(roots @ roots.T, 0)  # touching[a, b]: roots a and b are not at right angles
    unvisited = set(range(len(roots)))
    found = []
    while unvisited:
        start = unvisited.pop()
        family, frontier = {start}, [start]
        while frontier:
            a = frontier.pop()
            for b in np.flatnonzero(touching[a]):
                if b in unvisited:
                    unvisited.remove(b)
                    family.add(b)
                    frontier.append(b)
        found.append(roots[sorted(family)])
    return sorted(found, key=len, reverse=True)


def rank(family) -> int:
    """How many independent directions the family's roots span: the rank of that group."""
    return int(np.linalg.matrix_rank(np.asarray(family, dtype=float)))

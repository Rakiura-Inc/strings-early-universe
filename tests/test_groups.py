import itertools

import numpy as np

import ffmodels as ff


def so_roots(n, offset=0, width=22):
    """The roots of SO(2n) on fermions offset..offset+n-1."""
    roots = []
    for i, j in itertools.combinations(range(offset, offset + n), 2):
        for si, sj in itertools.product([1, -1], repeat=2):
            r = np.zeros(width)
            r[i], r[j] = si, sj
            roots.append(r)
    return np.array(roots)


def test_two_factors_split_into_two_families():
    roots = np.vstack([so_roots(8), so_roots(14, offset=8)])
    families = ff.groups.families(roots)
    assert [len(f) for f in families] == [2 * 14 * 13, 2 * 8 * 7]
    assert [ff.groups.rank(f) for f in families] == [14, 8]


def test_so4_is_two_su2():
    families = ff.groups.families(so_roots(2))
    assert [(len(f), ff.groups.rank(f)) for f in families] == [(2, 1), (2, 1)]

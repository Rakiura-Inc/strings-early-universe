import numpy as np

import ffmodels as ff


def test_neveu_schwarz_sector_gives_the_so44_roots():
    roots = ff.charges.right_moving(np.zeros(22), 2)
    assert roots.shape == (2 * 22 * 21, 22)  # every +-e_i +-e_j
    assert np.allclose((roots**2).sum(axis=1), 2)


def test_ramond_entries_carry_half_charges():
    sector = np.array([1.0] * 8 + [0.0] * 14)
    roots = ff.charges.right_moving(sector, 2)
    assert len(roots) == 2**8  # +-1/2 on the eight Ramond fermions, nothing else fits
    assert np.allclose(np.abs(roots[:, :8]), 0.5)


def test_nothing_fits_when_the_half_charges_alone_are_too_long():
    sector = np.array([1.0] * 12 + [0.0] * 10)
    assert ff.charges.right_moving(sector, 2).shape == (0, 22)


def test_fractional_entries():
    roots = ff.charges.right_moving(np.array([2 / 3, 0.0]), 1 / 9 + 1)
    assert sorted(map(tuple, np.round(roots, 6))) == [(0.333333, -1.0), (0.333333, 1.0)]

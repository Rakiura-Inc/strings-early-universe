"""The notebook's own functions reproduce the Order 2 row of Moore et al. 2011, Table 2."""

import itertools
import math

import pandas as pd
import pytest

from .notebook_code import definitions

NB = definitions("01_build_layer1_order2.ipynb", math=math, product=itertools.product, pd=pd)


def build(n1, k20, k21):
    basis = [NB["ONE"], NB["S"], NB["alpha"](n1)]
    k = NB["gso_matrix"](basis, 0, k20, k21)
    return NB["gauge_group"](NB["gauge_roots"](basis, k)), NB["supersymmetries"](basis, k)


def test_allowed_n1_are_the_multiples_of_4():
    ok = [n1 for n1 in range(1, 23) if NB["modular_invariant"]([NB["ONE"], NB["S"], NB["alpha"](n1)])]
    assert ok == [4, 8, 12, 16, 20]


def test_starting_model_is_so44_with_n4():
    assert build(0, 0, 0) == ("SO(44)", 4)


@pytest.mark.parametrize(
    ("n1", "k21", "expected"),
    [
        (4, 0, ("SO(44)", 4)),
        (4, 1, ("SO(36) x SO(8)", 0)),
        (8, 0, ("SO(28) x E8", 4)),
        (8, 1, ("SO(28) x SO(16)", 0)),
        (12, 1, ("SO(24) x SO(20)", 0)),
        (20, 0, ("SO(40) x SU(2) x SU(2)", 4)),
    ],
)
def test_known_models(n1, k21, expected):
    assert build(n1, 0, k21) == expected


def test_table_2_order_2_counts():
    models = {
        (n1, k20, k21): build(n1, k20, k21)
        for n1 in [4, 8, 12, 16, 20]
        for k20, k21 in itertools.product([0, 1], repeat=2)
    }
    assert len(models) == 20  # "Permutation" column
    assert all(models[n1, 0, k21] == models[n1, 1, k21] for n1, _, k21 in models)  # k20 changes nothing
    unique = set(models.values())
    assert len({key[::2] for key in models}) == 10  # "GSO projection" column
    assert len(unique) == 10
    assert sum(n == 4 for _, n in unique) == 5


def test_supersymmetric_groups_match_table_1_of_the_2009_paper():
    """Robinson, Cleaver and Hunziker 2009, Table 1 (factors compared in any order)."""
    table_1 = {
        4: {"SO(44)"},
        8: {"SO(28)", "E8"},
        12: {"SO(20)", "SO(24)"},
        16: {"SO(12)", "SO(32)"},
        20: {"SO(40)", "SU(2)"},
    }
    for n1, factors in table_1.items():
        group, n_susy = build(n1, 0, 0)
        assert n_susy == 4
        assert set(group.split(" x ")) == factors

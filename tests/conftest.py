"""Shared fixtures: no plots on screen, and a clean notebook session for every test."""

import matplotlib as mpl

mpl.use("Agg")

import matplotlib.pyplot as plt
import pytest

import ffmodels as ff


@pytest.fixture(autouse=True)
def fresh_session(monkeypatch, tmp_path):
    """Every test starts offline, with no saved answers and its own hand-in folder."""
    monkeypatch.setenv("RAKIURA_LIVE", "0")
    for name in ("RAKIURA_KEY", "RAKIURA_STEP", "FFMODELS_STEPS"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setattr(ff.portal, "state", ff.portal._State(handin_dir=str(tmp_path / "handin")))
    stores = (ff.record._answers, ff.record._predictions, ff.record._reveals, ff.record._figures)
    for store in stores:
        store.clear()
    yield
    for store in stores:
        store.clear()
    plt.close("all")

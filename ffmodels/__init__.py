"""ffmodels: the plumbing behind the Strings & the Early Universe bootcamp notebooks.

Library for plumbing, notebook for method and judgment. This package lists candidate charge
vectors, splits roots into families, records answers and connects to Rakiura. The physics a member
learns (basis vectors, modular invariance, the GSO projection, naming a gauge group) is written out
in the notebooks, where members read it.
"""

from . import charges, groups, portal, record

__version__ = "0.1.0"

__all__ = ["__version__", "charges", "groups", "portal", "record"]

"""Run a notebook's own definitions in a test, so the method a member reads is the method tested.

Only the imports, functions and plain constants of each code cell run: nothing that builds models
or records answers.
"""

import ast
import json
from pathlib import Path

import numpy as np

import ffmodels as ht

NOTEBOOKS = Path(__file__).parent.parent / "notebooks"


SAFE_CALLS = {"len", "enumerate", "range", "zip", "dict", "list", "sorted", "set"}
NUMPY_BUILDERS = {"array", "ones", "zeros"}


def _is_safe(part) -> bool:
    """False for anything that could download, fit or draw: any call but a few builtins, any lookup."""
    if isinstance(part, ast.Call):
        func = part.func
        if isinstance(func, ast.Attribute):  # building a constant array, such as np.ones(32)
            return isinstance(func.value, ast.Name) and func.value.id == "np" and func.attr in NUMPY_BUILDERS
        return isinstance(func, ast.Name) and func.id in SAFE_CALLS
    return not isinstance(part, ast.Subscript)


def _is_definition(node) -> bool:
    if isinstance(node, (ast.Import, ast.ImportFrom, ast.FunctionDef)):
        return True
    if isinstance(node, ast.Assign):  # a constant, or a table of names built from constants
        return all(_is_safe(part) for part in ast.walk(node.value))
    return False


def definitions(notebook: str, **names) -> dict:
    """The notebook's functions and constants, with `names` (and np, pd, plt, ht) already defined."""
    namespace = {"np": np, "ff": ht, **names}
    for cell in json.loads((NOTEBOOKS / notebook).read_text())["cells"]:
        source = "".join(cell["source"])
        if cell["cell_type"] != "code" or source.lstrip().startswith(("%", "#!")) or "%pip" in source:
            continue
        for node in ast.parse(source).body:
            if not _is_definition(node):
                continue
            code = compile(ast.Module(body=[node], type_ignores=[]), notebook, "exec")
            try:
                exec(code, namespace)  # noqa: S102 - our own notebooks, read in a test
            except NameError:
                continue  # a value worked out from a result, such as converged = N_STEPS > 50 * tau
    return namespace

"""Shared test helpers.

The topic folders have hyphens in their names, so they can't be imported as
packages. Instead, each test adds the folder it needs to Python's search path.
"""

import contextlib
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def use_folder(name):
    """Make the modules in a topic folder importable."""
    path = str(ROOT / name)
    if path not in sys.path:
        sys.path.insert(0, path)


def printed_lines(function, *args):
    """Run a function that prints its answer, and return the printed lines."""
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        function(*args)
    return buffer.getvalue().splitlines()

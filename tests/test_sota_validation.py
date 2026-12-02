"""Offline tests for the existing SOTA message builder."""

import ast
import unittest
from pathlib import Path
from types import SimpleNamespace


class Field:
    def __init__(self, value):
        self.value = value

    def get(self):
        return self.value


def load_message_builder():
    """Extract only the method; never start the GUI."""

    source = (
        Path(__file__).resolve().parents[1]
        / "JS8CallUtils_v2.py"
    )

    tree = ast.parse(source.read_text())

    page_class = next(
        n for n in tree.body
        if isinstance(n, ast.ClassDef)
        and n.name == "MessagePage"
    )

    method = next(
        n for n in page_class.body
        if isinstance(n, ast.FunctionDef)
        and n.name == "createMessageString"
    )

    module = ast.Module(body=[method], type_ignores=[])
    namespace = {}

    exec(compile(module, str(source), "exec"), namespace)

    return namespace["createMessageString"]


class TestSOTAValidation(unittest.TestCase):

    def test_empty_sota_note_is_rejected(self):
        """An empty SOTA note must fail validation."""

        page = SimpleNamespace(
            combo=Field("SOTA Spot"),
            tocall=Field("APRS2SOTA"),
            sotaref=Field("W1/AA-001"),
            sotafreq=Field("7.032"),
            sotaMode=Field("CW"),
            sotaNote=Field(""),
            controller=SimpleNamespace(seq=1),
        )

        build = load_message_builder()
        result = build(page)

        self.assertTrue(
            result.startswith("Error"),
            f"Empty SOTA note incorrectly accepted: {result}"
        )


if __name__ == "__main__":
    unittest.main()

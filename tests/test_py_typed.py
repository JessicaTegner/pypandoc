import unittest
from pathlib import Path

import pypandoc


class TestPackaging(unittest.TestCase):
    def test_py_typed_marker_exists(self):
        """PEP 561 py.typed marker file must exist inside the pypandoc package."""
        py_typed = Path(pypandoc.__file__).with_name("py.typed")
        self.assertTrue(py_typed.is_file(), f"Missing {py_typed}")


if __name__ == "__main__":
    unittest.main()

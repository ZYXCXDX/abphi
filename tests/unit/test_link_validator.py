from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
SPEC = spec_from_file_location("link_validator", ROOT / "scripts" / "validate-links.py")
if SPEC is None or SPEC.loader is None:
    raise ImportError("Cannot load validator")
module = module_from_spec(SPEC)
SPEC.loader.exec_module(module)

class LinkValidatorTests(unittest.TestCase):
    def test_valid_relative_link_and_anchor(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "target.md").write_text("# Target\n", encoding="utf-8")
            (root / "source.md").write_text("[target](target.md#target)\n", encoding="utf-8")
            self.assertEqual(module.validate(root), [])

    def test_broken_link_is_reported(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "source.md").write_text("[missing](missing.md)\n", encoding="utf-8")
            self.assertTrue(any("broken local link" in e for e in module.validate(root)))

    def test_links_inside_fences_are_ignored(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "source.md").write_text("~~~md\n[x](missing.md)\n~~~\n", encoding="utf-8")
            self.assertEqual(module.validate(root), [])

if __name__ == "__main__":
    unittest.main()

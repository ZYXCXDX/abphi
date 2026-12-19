from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
SPEC = spec_from_file_location("frontmatter_validator", ROOT / "scripts" / "validate-frontmatter.py")
if SPEC is None or SPEC.loader is None:
    raise ImportError("Cannot load validator")
module = module_from_spec(SPEC)
SPEC.loader.exec_module(module)

class FrontmatterValidatorTests(unittest.TestCase):
    def test_valid_fixture_parses(self):
        data = module.parse_frontmatter(ROOT / "tests/fixtures/frontmatter-valid.md")
        self.assertEqual(data["id"], "fixture-valid-document")

    def test_invalid_metadata_is_reported(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "invalid.md").write_text(
                "---\nid: Bad ID\ntitle: Invalid\ntype: guide\ndomain: tests\ntags: text\n---\n",
                encoding="utf-8",
            )
            errors = module.validate(root)
            self.assertTrue(any("invalid id format" in item for item in errors))
            self.assertTrue(any("tags must be a list" in item for item in errors))

    def test_duplicate_ids_are_reported(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            doc = "---\nid: same-id\ntitle: One\ntype: guide\ndomain: tests\n---\n"
            (root / "a.md").write_text(doc, encoding="utf-8")
            (root / "b.md").write_text(doc.replace("title: One", "title: Two"), encoding="utf-8")
            self.assertTrue(any("duplicate id" in item for item in module.validate(root)))

if __name__ == "__main__":
    unittest.main()

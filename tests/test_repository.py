from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = spec_from_file_location(
    "validate_repository",
    ROOT / "scripts" / "validate-repository.py",
)
if SPEC is None or SPEC.loader is None:
    raise ImportError("Could not load scripts/validate-repository.py")
validate_repository = module_from_spec(SPEC)
SPEC.loader.exec_module(validate_repository)


class RepositoryValidationTests(unittest.TestCase):
    def test_current_repository_has_no_validation_errors(self):
        errors = validate_repository.validate(ROOT)
        self.assertEqual(errors, [], "\\n".join(errors))

    def test_markdown_file_discovery_is_nonempty(self):
        self.assertGreater(len(validate_repository.markdown_files(ROOT)), 10)

    def test_frontmatter_parser_rejects_non_mapping(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "bad.md"
            path.write_text("---\\n- item\\n---\\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                validate_repository.parse_frontmatter(path)


if __name__ == "__main__":
    unittest.main()

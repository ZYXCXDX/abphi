from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
SPEC = spec_from_file_location("taxonomy_validator", ROOT / "scripts" / "validate-taxonomy.py")
if SPEC is None or SPEC.loader is None:
    raise ImportError("Cannot load validator")
module = module_from_spec(SPEC)
SPEC.loader.exec_module(module)

class TaxonomyValidatorTests(unittest.TestCase):
    def test_security_and_observability_are_required(self):
        self.assertIn("Coding/Tech-Stack/Security/SELECTION-RULES.md", module.REQUIRED_FILES)
        self.assertIn("Coding/Tech-Stack/Observability/Logging", module.REQUIRED_DIRS)

    def test_incomplete_root_reports_missing_entries(self):
        with tempfile.TemporaryDirectory() as temp:
            errors = module.validate(Path(temp))
            self.assertTrue(any("START-HERE.md" in item for item in errors))
            self.assertTrue(any("Coding/Tech-Stack/Security" in item for item in errors))

if __name__ == "__main__":
    unittest.main()

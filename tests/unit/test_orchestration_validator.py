from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
SPEC = spec_from_file_location("orchestration_validator", ROOT / "scripts" / "validate-orchestration.py")
if SPEC is None or SPEC.loader is None:
    raise ImportError("Cannot load orchestration validator")
module = module_from_spec(SPEC)
SPEC.loader.exec_module(module)

class OrchestrationValidatorTests(unittest.TestCase):
    def test_all_orchestration_metadata_is_valid(self):
        self.assertEqual(module.validate(ROOT), [])

    def test_cycle_is_detected(self):
        self.assertTrue(module.has_cycle({"a": ["c"], "b": ["a"], "c": ["b"]}))

    def test_acyclic_dependencies_are_accepted(self):
        self.assertFalse(module.has_cycle({"a": [], "b": ["a"], "c": ["b"]}))

if __name__ == "__main__":
    unittest.main()

from pathlib import Path
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[2]

class RoleRegistryTests(unittest.TestCase):
    def test_single_agent_is_a_first_class_execution_mode(self):
        data = yaml.safe_load((ROOT / "Agents/Orchestration/roles.yaml").read_text(encoding="utf-8"))
        self.assertIsInstance(data.get("roles"), list)
        self.assertGreaterEqual(len(data["roles"]), 10)
        self.assertTrue(data["policy"]["single_agent_baseline"])
        self.assertFalse(data["policy"]["distinct_worker_required"])

if __name__ == "__main__":
    unittest.main()

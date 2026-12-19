from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]

class RepositoryIntegrationTests(unittest.TestCase):
    def test_repository_validator_succeeds(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/validate-repository.py")],
            cwd=ROOT, capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_major_domains_have_indexes(self):
        required = ["Shared", "Text", "Coding", "Data", "Reasoning", "Agents",
                    "Documents", "Diagrams", "Image", "Audio", "Video", "Alt-Refs"]
        for directory in required:
            self.assertTrue((ROOT / directory / "README.md").is_file(), directory)

    def test_repository_map_preview_button_is_present(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("htmlpreview.github.io/?https://raw.githubusercontent.com/ZYXCXDX/abphi/main/docs/RepoMap.html", text)

if __name__ == "__main__":
    unittest.main()

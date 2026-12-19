from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]

def load(name, filename):
    spec = spec_from_file_location(name, ROOT / "scripts" / filename)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load {filename}")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

repomap = load("repomap_generator", "generate-repomap.py")
manifest = load("manifest_generator", "generate-index.py")

class RepositoryGeneratorTests(unittest.TestCase):
    def test_repomap_includes_dotfiles_and_workflows_with_absolute_links(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / ".gitignore").write_text("*.log\n", encoding="utf-8")
            workflow = root / ".github/workflows"
            workflow.mkdir(parents=True)
            (workflow / "ci.yml").write_text("name: CI\n", encoding="utf-8")
            vendor = root / "vendor/CLI-Anything"
            vendor.mkdir(parents=True)
            (vendor / "README.md").write_text("# Vendor\n", encoding="utf-8")
            rendered = repomap.render(root)
            self.assertIn(".gitignore", rendered)
            self.assertIn(".github/workflows/ci.yml", rendered)
            self.assertIn("github.com/HKUDS/CLI-Anything", rendered)
            self.assertIn("github.com/ZYXCXDX/abphi/blob/main/.github/workflows/ci.yml", rendered)
            self.assertNotIn("vendor/CLI-Anything/README.md", rendered)

    def test_manifest_skips_templates_and_test_fixtures(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            docs = root / "docs"
            docs.mkdir()
            (docs / "guide.md").write_text(
                "---\nid: guide-one\ntitle: Guide\ntype: guide\ndomain: docs\n---\n# Guide\n",
                encoding="utf-8",
            )
            templates = root / "_templates"
            templates.mkdir()
            (templates / "template.md").write_text(
                "---\nid: template-one\ntitle: Template\ntype: template\ndomain: docs\n---\n",
                encoding="utf-8",
            )
            fixtures = root / "tests/fixtures"
            fixtures.mkdir(parents=True)
            (fixtures / "fixture.md").write_text(
                "---\nid: test-fixture\ntitle: Fixture\ntype: reference\ndomain: tests\n---\n",
                encoding="utf-8",
            )
            result = manifest.generate(root)
            self.assertEqual([item["id"] for item in result["documents"]], ["guide-one"])

if __name__ == "__main__":
    unittest.main()

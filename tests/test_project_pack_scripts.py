import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skill" / "project-orchestrator" / "scripts"


def run_script(name: str, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPTS / name), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )


class ProjectPackScriptTests(unittest.TestCase):
    def test_minimal_profile_creates_only_minimal_files(self):
        expected = {
            "PROJECT_BRIEF.md",
            "DEVELOPMENT_RULES.md",
            "IMPLEMENTATION_PLAN.md",
            "DECISIONS.md",
            "PROJECT_STATE.md",
        }
        with tempfile.TemporaryDirectory() as temp:
            result = run_script("init_project_pack.py", temp, "--profile", "minimal")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual({path.name for path in Path(temp).iterdir()}, expected)

    def test_standard_ui_profile_includes_design_spec(self):
        with tempfile.TemporaryDirectory() as temp:
            result = run_script(
                "init_project_pack.py", temp, "--profile", "standard", "--ui"
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue((Path(temp) / "DESIGN_SPEC.md").is_file())
            self.assertTrue((Path(temp) / "ARCHITECTURE.md").is_file())

    def test_existing_file_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as temp:
            brief = Path(temp) / "PROJECT_BRIEF.md"
            brief.write_text("keep me", encoding="utf-8")
            result = run_script("init_project_pack.py", temp, "--profile", "minimal")
            self.assertEqual(result.returncode, 2)
            self.assertIn("PROJECT_BRIEF.md", result.stderr)
            self.assertEqual(brief.read_text(encoding="utf-8"), "keep me")

    def test_validator_reports_missing_required_files(self):
        with tempfile.TemporaryDirectory() as temp:
            result = run_script("validate_project_pack.py", temp, "--profile", "minimal")
            self.assertEqual(result.returncode, 1)
            self.assertIn("MISSING PROJECT_BRIEF.md", result.stdout)

    def test_validator_rejects_placeholder_markers(self):
        with tempfile.TemporaryDirectory() as temp:
            initialized = run_script("init_project_pack.py", temp, "--profile", "minimal")
            self.assertEqual(initialized.returncode, 0, initialized.stderr)
            brief = Path(temp) / "PROJECT_BRIEF.md"
            brief.write_text("# Brief\n\nTODO replace this\n", encoding="utf-8")
            result = run_script("validate_project_pack.py", temp, "--profile", "minimal")
            self.assertEqual(result.returncode, 1)
            self.assertIn("PLACEHOLDER PROJECT_BRIEF.md:3", result.stdout)

    def test_validator_requires_design_spec_for_ui(self):
        with tempfile.TemporaryDirectory() as temp:
            initialized = run_script("init_project_pack.py", temp, "--profile", "standard")
            self.assertEqual(initialized.returncode, 0, initialized.stderr)
            result = run_script(
                "validate_project_pack.py", temp, "--profile", "standard", "--ui"
            )
            self.assertEqual(result.returncode, 1)
            self.assertIn("MISSING DESIGN_SPEC.md", result.stdout)

    def test_validator_accepts_complete_standard_pack(self):
        with tempfile.TemporaryDirectory() as temp:
            initialized = run_script(
                "init_project_pack.py", temp, "--profile", "standard", "--ui"
            )
            self.assertEqual(initialized.returncode, 0, initialized.stderr)
            result = run_script(
                "validate_project_pack.py", temp, "--profile", "standard", "--ui"
            )
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertIn("VALID", result.stdout)


if __name__ == "__main__":
    unittest.main()

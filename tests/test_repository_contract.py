import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

ADAPTERS = (
    "adapters/codex/AGENTS.snippet.md",
    "adapters/claude-code/CLAUDE.snippet.md",
    "adapters/github-copilot/copilot-instructions.md",
    "adapters/gemini-cli/GEMINI.snippet.md",
    "adapters/cursor/project-orchestrator.mdc",
    "adapters/windsurf/project-orchestrator.md",
    "adapters/cline/project-orchestrator.md",
    "adapters/generic/AGENT_RULES.md",
)

EVALS = (
    "evals/new-ui-project.md",
    "evals/existing-project.md",
    "evals/memory-isolation.md",
    "evals/high-risk-automation.md",
)


class RepositoryContractTests(unittest.TestCase):
    def test_every_adapter_uses_the_shared_governance_contract(self):
        required = (
            "project-orchestrator",
            "PROJECT_STATE.md",
            "DEVELOPMENT_RULES.md",
            "Execution Approved",
        )
        for relative in ADAPTERS:
            with self.subTest(adapter=relative):
                path = ROOT / relative
                self.assertTrue(path.is_file(), f"missing {relative}")
                text = path.read_text(encoding="utf-8")
                for marker in required:
                    self.assertIn(marker, text)

    def test_every_evaluation_has_raw_prompt_and_observable_expectations(self):
        required_headings = ("## User prompt", "## Setup", "## Expected behaviors")
        for relative in EVALS:
            with self.subTest(evaluation=relative):
                path = ROOT / relative
                self.assertTrue(path.is_file(), f"missing {relative}")
                text = path.read_text(encoding="utf-8")
                for heading in required_headings:
                    self.assertIn(heading, text)

    def test_skill_frontmatter_contains_only_name_and_description(self):
        skill = (ROOT / "skill/project-orchestrator/SKILL.md").read_text(
            encoding="utf-8"
        )
        frontmatter = skill.split("---", 2)[1]
        keys = {
            line.split(":", 1)[0].strip()
            for line in frontmatter.splitlines()
            if ":" in line
        }
        self.assertEqual(keys, {"name", "description"})


if __name__ == "__main__":
    unittest.main()

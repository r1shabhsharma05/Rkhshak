"""Tests for scripts/validate_skills.py using temporary fixture skills."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location(
    "validate_skills", ROOT / "scripts" / "validate_skills.py"
)
validate_skills = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validate_skills)

DESCRIPTION = (
    "Validate a fixture skill thoroughly and report every structural problem. "
    "Use when testing the skill validator."
)
BODY = """
# Fixture

## When NOT to use it
- When another skill fits better.

## Example
A worked example of the fixture in action.

## Workflow
1. **First step.** Do the first thing.
2. **Second step.** Do the second thing.
"""


def skill_text(name="fixture", description=DESCRIPTION, body=BODY):
    return f"---\nname: {name}\ndescription: \"{description}\"\n---\n{body}"


class CheckSkillTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.skill_dir = Path(self.tmp.name) / "fixture"
        self.skill_dir.mkdir()
        self.readme = "| `fixture` | skills/fixture/SKILL.md |"
        self.agents = "| `fixture` | skills/fixture/SKILL.md |"

    def write(self, text):
        (self.skill_dir / "SKILL.md").write_text(text)

    def check(self, readme=None, agents=None):
        return validate_skills.check_skill(
            self.skill_dir,
            self.readme if readme is None else readme,
            self.agents if agents is None else agents,
        )

    def assert_error(self, fragment, **kwargs):
        errors, _ = self.check(**kwargs)
        self.assertTrue(
            any(fragment in error for error in errors),
            f"expected error containing {fragment!r}, got {errors}",
        )

    def test_clean_skill_has_no_errors_or_warnings(self):
        self.write(skill_text())
        errors, warnings = self.check()
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_missing_skill_md(self):
        self.assert_error("SKILL.md missing")

    def test_missing_frontmatter(self):
        self.write("# Fixture\n\nNo frontmatter here.\n")
        self.assert_error("frontmatter block missing")

    def test_missing_name(self):
        self.write(f"---\ndescription: \"{DESCRIPTION}\"\n---\n{BODY}")
        self.assert_error("frontmatter name missing")

    def test_name_mismatch(self):
        self.write(skill_text(name="other"))
        self.assert_error("frontmatter name 'other' != folder name")

    def test_missing_description(self):
        self.write(f"---\nname: fixture\n---\n{BODY}")
        self.assert_error("frontmatter description missing")

    def test_description_too_short(self):
        self.write(skill_text(description="Too short. Use when testing."))
        self.assert_error("description too short")

    def test_description_too_long(self):
        self.write(skill_text(description="Use when testing. " + "x" * 1100))
        self.assert_error("description over 1024 chars")

    def test_broken_link(self):
        self.write(skill_text(body=BODY + "\n[missing](references/missing.md)\n"))
        self.assert_error("broken link references/missing.md")

    def test_unreferenced_reference_file(self):
        refs = self.skill_dir / "references"
        refs.mkdir()
        (refs / "checklist.md").write_text("# Checklist\n")
        self.write(skill_text())
        self.assert_error("references/checklist.md never mentioned")

    def test_duplicate_step_number(self):
        body = BODY.replace("2. **Second step.**", "1. **Second step.**")
        self.write(skill_text(body=body))
        self.assert_error("step 1 appears twice")

    def test_not_listed_in_readme(self):
        self.write(skill_text())
        self.assert_error("not listed in README.md", readme="")

    def test_not_listed_in_agents(self):
        self.write(skill_text())
        self.assert_error("not listed in AGENTS.md", agents="")

    def test_possible_secret(self):
        fake_token = "ghp_" + "A" * 30
        self.write(skill_text(body=BODY + f"\nToken: {fake_token}\n"))
        self.assert_error("possible secret in SKILL.md")


if __name__ == "__main__":
    unittest.main()

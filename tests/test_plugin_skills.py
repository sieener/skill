#!/usr/bin/env python3
"""The plugin ships the same skills in every CLI.

Claude Code and Codex read `.claude-plugin/plugin.json`, Pi reads `pi.skills` in `package.json`,
and Antigravity reads its default `skills/` folder plus the folders its own manifest lists.
"""

import json
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent


def skill_names(folder):
    """Names of the skills a listed path holds: itself when it is a skill, else its children."""
    if (folder / "SKILL.md").exists():
        return {folder.name}
    return {d.name for d in folder.iterdir() if (d / "SKILL.md").exists()}


def from_list(paths):
    return set().union(*(skill_names(REPO / p) for p in paths))


class PluginSkills(unittest.TestCase):
    def setUp(self):
        self.claude = json.loads((REPO / ".claude-plugin/plugin.json").read_text())["skills"]

    def test_pi_lists_the_claude_skills(self):
        pi = json.loads((REPO / "package.json").read_text())["pi"]["skills"]
        self.assertEqual(pi, self.claude)

    def test_antigravity_loads_the_claude_skills(self):
        manifest = json.loads((REPO / ".antigravity-plugin/plugin.json").read_text())
        # Antigravity loads skills/<name>/ by default; this repo nests skills one level deeper.
        loaded = from_list(manifest["skills"]) | skill_names(REPO / "skills")
        self.assertEqual(sorted(loaded), sorted(from_list(self.claude)))

    def test_one_version(self):
        claude = json.loads((REPO / ".claude-plugin/plugin.json").read_text())["version"]
        antigravity = json.loads((REPO / ".antigravity-plugin/plugin.json").read_text())["version"]
        self.assertEqual(antigravity, claude)


if __name__ == "__main__":
    unittest.main()

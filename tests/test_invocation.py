#!/usr/bin/env python3
"""Checks that a skill is user-invoked in both harnesses or neither (.agents/invocation.md)."""

import unittest
from pathlib import Path

import yaml

SKILLS = Path(__file__).resolve().parent.parent / "skills"


def disables_model(skill_dir):
    text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    meta = yaml.safe_load(text[4:text.index("\n---", 4)])
    return meta.get("disable-model-invocation", False) is True


def codex_forbids_implicit(skill_dir):
    path = skill_dir / "agents" / "openai.yaml"
    if not path.exists():
        # .agents/invocation.md: every skill carries one.
        raise AssertionError(f"{path} is missing")
    policy = yaml.safe_load(path.read_text(encoding="utf-8")).get("policy") or {}
    return policy.get("allow_implicit_invocation", True) is False


class InvocationFlags(unittest.TestCase):
    def test_claude_and_codex_agree(self):
        for skill_md in sorted(SKILLS.rglob("SKILL.md")):
            d = skill_md.parent
            with self.subTest(skill=d.name):
                self.assertEqual(disables_model(d), codex_forbids_implicit(d),
                                 "disable-model-invocation and allow_implicit_invocation differ")


if __name__ == "__main__":
    unittest.main()

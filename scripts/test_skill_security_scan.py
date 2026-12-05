"""Regression tests for the advisory skill scan boundary and verdicts."""

import json
import os
import tempfile
import unittest
from pathlib import Path, PurePosixPath
from unittest.mock import patch

import skill_security_scan as screening


class SkillSecurityScanTest(unittest.TestCase):
    def test_selects_nested_skill_and_parent_for_a_move(self) -> None:
        parent = PurePosixPath("bundle")
        child = parent / "skills" / "child"
        paths = b"bundle/references/item.md\0bundle/skills/child/scripts/item.py\0other/README.md\0"
        with patch.object(screening, "git", return_value=paths) as git:
            self.assertEqual(
                screening.changed_skills("base", "head", {parent, child}), [parent, child]
            )
        self.assertIn("--no-renames", git.call_args.args)

    def test_git_tree_rejects_symlinks_and_gitlinks(self) -> None:
        tree = (
            b"100644 blob a\tskill/SKILL.md\0"
            b"100755 blob b\tskill/scripts/tool.py\0"
            b"120000 blob c\tskill/references/link.md\0"
            b"160000 commit d\tskill/other\0"
        )
        with patch.object(screening, "git", return_value=tree):
            self.assertEqual(
                screening.regular_files("candidate"),
                {PurePosixPath("skill/SKILL.md"): "a", PurePosixPath("skill/scripts/tool.py"): "b"},
            )

    def test_stages_public_runtime_files_without_configs_or_child_skill(self) -> None:
        parent = PurePosixPath("bundle")
        child = parent / "skills" / "child"
        paths = (
            "SKILL.md",
            "references/example.md",
            "scripts/helper.py",
            "scripts/mcp_config.json",
            "references/.env",
            "evals/evals.json",
            "skills/child/SKILL.md",
        )
        files = {parent / path: path for path in paths}
        with (
            tempfile.TemporaryDirectory() as directory,
            patch.object(screening, "git", return_value=b"public bytes"),
        ):
            target = screening.stage(parent, {parent, child}, files, Path(directory))
            staged = {
                str(path.relative_to(target.parent))
                for path in target.parent.rglob("*")
                if path.is_file()
            }
            self.assertEqual(staged, {"SKILL.md", "references/example.md", "scripts/helper.py"})
            self.assertEqual(target.read_bytes(), b"public bytes")

    def test_empty_or_failed_snyk_result_is_not_clean(self) -> None:
        payloads: tuple[dict[str, object], ...] = (
            {"scan_path_responses": []},
            {"scan_path_responses": [{"error": {"is_failure": True}}]},
            {"scan_path_responses": [{"skill_risks": []}]},
            {"scan_path_responses": [{"server_risks": [{"name": "unexpected"}]}]},
        )
        for payload in payloads:
            with self.subTest(payload=payload), self.assertRaises(ValueError):
                screening.parse_snyk(json.dumps(payload), "skill")

    def test_snyk_finding_retains_rating_and_evidence(self) -> None:
        payload = {
            "scan_path_responses": [
                {
                    "skill_risks": [
                        {
                            "name": "skill",
                            "files": [{"name": "SKILL.md"}],
                            "risk_indexes": {
                                "third_party_content_exposure": {
                                    "score": 300,
                                    "evidence": "example",
                                }
                            },
                        }
                    ],
                }
            ],
        }
        self.assertEqual(
            screening.parse_snyk(json.dumps(payload), "skill"),
            {
                "status": "findings",
                "scanned_files": ["SKILL.md"],
                "findings": [
                    {
                        "indicator": "third_party_content_exposure",
                        "severity": "medium",
                        "score": 300,
                        "evidence": "example",
                    }
                ],
            },
        )

    def test_snyk_without_token_cannot_launch_scanner(self) -> None:
        with (
            patch.dict(os.environ, {"SNYK_TOKEN": ""}),
            patch.object(screening, "scan") as scan,
        ):
            self.assertEqual(
                screening.scan_snyk(Path("skill/SKILL.md"), Path("."))["status"], "skipped"
            )
        scan.assert_not_called()


if __name__ == "__main__":
    unittest.main()

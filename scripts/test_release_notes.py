"""Offline checks for the announcement and draft publication boundary."""

import io
import json
import os
import unittest
from contextlib import redirect_stdout
from dataclasses import replace
from pathlib import Path
from unittest.mock import patch

import release_notes as notes

SHA = "a" * 40
TAG = "v1.2.0"
PREV = "v1.1.0"
LOG = f"## [1.2.0]({notes.BASE}/compare/{PREV}...{TAG}) (2026-12-17)\n\n### Features\n\n* Add tools"
ROOT = f"{notes.BASE}/tree/{TAG}"
BODY = f"""## What's new in {TAG}

The [`catalog`]({ROOT}/catalog) skill helps find the right tools.

### Operations

| Skill | What it covers |
| --- | --- |
| [`backup`]({ROOT}/kit/skills/backup) | Backup planning and recovery. |

### Updates to existing skills

[`audit`]({ROOT}/audit) now includes the commands from `old-cli`.

---

{LOG}"""
C = notes.Candidate(
    TAG,
    SHA,
    PREV,
    LOG,
    {"catalog", "kit/skills/backup"},
    {"audit"},
    {"old-cli"},
    {"catalog", "kit/skills/backup", "audit"},
)


class ReleaseNotesTest(unittest.TestCase):
    def test_release_please_stops_at_draft(self) -> None:
        config = json.loads(
            (Path(__file__).resolve().parents[1] / "release-please-config.json").read_text()
        )
        self.assertIs(config["packages"]["."].get("draft", config.get("draft")), True)

    def test_shape(self) -> None:
        notes.validate(C, BODY)
        notes.validate(C, BODY.replace("\n", "\r\n"))
        for old, new in [
            ("What's new", "News"),
            ("### Operations", "Operations"),
            ("Backup planning and recovery.", " "),
            ("kit/skills/backup", "wrong"),
            ("[`backup`]", "[`other`]"),
            (ROOT, ROOT.replace(TAG, "main")),
            ("Updates to existing skills", "Misc"),
            ("`old-cli`", "a former tool"),
            ("Add tools", "Edit tools"),
            ("### Features", ""),
            (LOG, LOG + "\nextra"),
        ]:
            with self.subTest(old=old), self.assertRaises(ValueError):
                notes.validate(C, BODY.replace(old, new))
        for bad in [LOG, "\n\n" + LOG, BODY + "\n\n" + LOG]:
            with self.assertRaises(ValueError):
                notes.validate(C, bad)

    def test_migration_links(self) -> None:
        notes.validate(C, BODY.replace("commands", "[commands](https://example.org/install)"))
        with self.assertRaises(ValueError):
            notes.validate(C, BODY.replace("[`audit`](", "("))

    def test_code_blocks(self) -> None:
        for before, after in [("~~~\n", "\n~~~"), ("    ", ""), ("```\n", "\n```")]:
            line = BODY.splitlines()[2]
            with self.assertRaises(ValueError):
                notes.validate(C, BODY.replace(line, before + line + after))

    def test_multiple_highlights(self) -> None:
        intro = BODY.split("### Operations")[0]
        rest = "### Updates" + BODY.split("### Updates")[1]
        link = f"[`backup`]({ROOT}/kit/skills/backup)"
        notes.validate(C, intro + link + " covers backups and recovery.\n\n" + rest)
        with self.assertRaises(ValueError):
            notes.validate(C, intro + link + "\n\n" + rest)

    def test_code_is_not_a_link(self) -> None:
        link = f"[`catalog`]({ROOT}/catalog)"
        with self.assertRaises(ValueError):
            notes.validate(C, BODY.replace(link, f"``{link}``"))
        notes.validate(C, BODY.replace("commands", f"[bundle]({ROOT}/kit) commands"))

    def test_no_skill_changes(self) -> None:
        plain = replace(C, added=set(), removed=set(), changed=set())
        notes.validate(plain, f"## What\u2019s new in {TAG}\n\nPackaging improvements.\n\n{LOG}")

    def test_inventory(self) -> None:
        def git(*args: str) -> str:
            if args[0] == "show":
                return (
                    '{".":"1.2.0"}'
                    if args[1].endswith("json")
                    else "# Changelog\n\n" + LOG + "\n\n## [1.1.0] earlier"
                )
            if args[0] == "ls-tree":
                paths = (C.added | C.changed) if args[-1] == SHA else (C.removed | C.changed)
                return "\0".join(
                    f"{p}/{f}.md" for p in paths | {"kit"} for f in ("SKILL", "README")
                )
            if args[0] == "diff":
                return "audit/references/doc.md\0old-cli/SKILL.md\0kit/skills/backup/SKILL.md"
            return SHA

        with patch.object(notes, "git", git):
            self.assertEqual(
                notes.candidate(SHA, TAG, PREV), replace(C, available=C.available | {"kit"})
            )
            for args in [(SHA, TAG, "v0.8.0"), ("main", TAG, PREV), (SHA, "v1.2.1", PREV)]:
                with self.assertRaises(ValueError):
                    notes.candidate(*args)

    def test_publication(self) -> None:
        draft = {
            "tag_name": TAG,
            "name": TAG,
            "target_commitish": SHA,
            "draft": True,
            "prerelease": False,
            "body": BODY,
        }
        latest = {"tag_name": PREV}
        with (
            patch.object(notes, "api") as api,
            patch.object(notes, "candidate", return_value=C),
            patch.object(notes, "git", return_value="") as git,
            patch.dict(os.environ, GITHUB_REF="refs/heads/main", GITHUB_REPOSITORY=notes.REPO),
            redirect_stdout(io.StringIO()) as log,
        ):
            api.side_effect = [draft, latest]
            notes.review("9", None)
            self.assertIn(BODY, log.getvalue())
            digest = log.getvalue().split()[-1]
            self.assertEqual(len(digest), 64)
            api.side_effect = [draft, latest, draft, latest]
            notes.review("9", None, True)
            with self.assertRaises(ValueError):
                notes.review("9", "")
            edited = {**draft, "name": "different"}
            api.side_effect = [edited, latest, draft, latest, edited]
            with self.assertRaises(ValueError):
                notes.review("9", digest)
            with self.assertRaises(ValueError):
                notes.review("9", digest)
            git.return_value = TAG
            api.side_effect = [draft, latest]
            with self.assertRaises(ValueError):
                notes.review("9", digest)
            self.assertTrue(all(len(call.args) == 1 for call in api.call_args_list))
            git.return_value = ""
            published = {**draft, "draft": False, "html_url": "url"}
            api.side_effect = [draft, latest, draft, {"object": {"sha": "wrong"}}]
            with self.assertRaises(ValueError):
                notes.review("9", digest)
            self.assertEqual(
                api.call_args_list[-1].args,
                ("git/refs", {"ref": f"refs/tags/{TAG}", "sha": SHA}, "POST"),
            )
            ref = {"object": {"sha": SHA}}
            api.side_effect = [draft, latest, draft, ref, ref, draft, published, ref]
            notes.review("9", digest)
            git.return_value = SHA
            api.side_effect = [draft, latest, draft, ref, draft, published, ref]
            notes.review("9", digest)
            self.assertEqual(api.call_args_list[-2].args, ("releases/9", {**draft, "draft": False}))
            api.side_effect = [published]
            with self.assertRaises(ValueError):
                notes.review("9", digest)

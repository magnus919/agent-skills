"""Check a Release Please draft or publish the exact reviewed text from main."""

import argparse
import hashlib
import json
import os
import re
import subprocess
from dataclasses import dataclass
from pathlib import PurePosixPath
from typing import Any

REPO = "magnus919/agent-skills"
BASE = f"https://github.com/{REPO}"
TAG = r"v[0-9]+\.[0-9]+\.[0-9]+"


def require(ok: bool, message: str) -> None:
    if not ok:
        raise ValueError(message)


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], text=True).rstrip("\n")


def api(endpoint: str, data: dict[str, Any] | None = None, method: str = "PATCH") -> dict[str, Any]:
    cmd = ["gh", "api", f"repos/{REPO}/{endpoint}"]
    if data is not None:
        cmd.extend(["--method", method, "--input", "-"])
    result: dict[str, Any] = json.loads(
        subprocess.check_output(cmd, input=json.dumps(data) if data else None, text=True)
    )
    return result


def skills(paths: set[str]) -> set[str]:
    return {str(PurePosixPath(p).parent) for p in paths if p.endswith("/SKILL.md")}


@dataclass
class Candidate:
    tag: str
    sha: str
    previous: str
    changelog: str
    added: set[str]
    changed: set[str]
    removed: set[str]
    available: set[str]


def candidate(sha: str, tag: str, previous: str) -> Candidate:
    require(bool(re.fullmatch(r"[0-9a-f]{40}", sha)), "Expected a full release commit SHA")
    require(all(re.fullmatch(TAG, t) for t in (tag, previous)), "Expected stable vX.Y.Z tags")
    require(
        git("merge-base", previous, sha) == git("rev-parse", previous + "^{commit}"),
        "Fetch main and tags",
    )
    require(
        git("merge-base", sha, "HEAD") == sha, "Release commit is outside this checkout's history"
    )
    require(
        git("rev-list", "--first-parent", "-1", "HEAD", "--", ".release-please-manifest.json")
        == sha,
        "Draft must target the latest version bump on main",
    )
    version = json.loads(git("show", f"{sha}:.release-please-manifest.json"))["."]
    require(tag == f"v{version}", "Version does not match the release manifest")
    sections = re.split(r"(?m)(?=^## \[)", git("show", f"{sha}:CHANGELOG.md"))
    prefix = f"## [{version}]({BASE}/compare/{previous}...{tag})"
    require(
        len(sections) > 1 and sections[1].startswith(prefix),
        "Unexpected changelog or previous release",
    )
    files = set(git("ls-tree", "-r", "--name-only", "-z", sha).split("\0"))
    old = skills(set(git("ls-tree", "-r", "--name-only", "-z", previous).split("\0")))
    current = skills(files)
    diff = git("diff", "--no-renames", "--name-only", "-z", previous, sha).split("\0")
    owners = old | current
    changed = set()
    for file in diff:
        for parent in PurePosixPath(file).parents:
            if str(parent) in owners:
                if str(parent) in old & current:
                    changed.add(str(parent))
                break
    return Candidate(
        tag,
        sha,
        previous,
        sections[1].strip(),
        current - old,
        changed,
        old - current,
        {p for p in current if p + "/README.md" in files},
    )


def skill_links(c: Candidate, intro: str) -> set[str]:
    linked = set()
    names = {p.split("/")[-1] for p in c.available}
    # Preserve backticks inside link labels but ignore code examples.
    visible = re.sub(r"(?<!\[)(`+).*?\1", "", re.sub(r"\[`([\w-]+)`\]", r"[\1]", intro))
    for name, url in re.findall(r"(?<![!\\])\[([^\]]+)\]\(([^)]*)\)", visible):
        path = url.removeprefix(f"{BASE}/tree/{c.tag}/")
        if name not in names and path not in c.available:
            continue
        require(
            url != path and path in c.available and name == path.split("/")[-1],
            f"Invalid skill link for {name}",
        )
        linked.add(path)
    return linked


def validate(c: Candidate, body: str) -> None:
    text = body.replace("\r\n", "\n").rstrip("\n")
    require(text.endswith("\n\n" + c.changelog), "Keep the complete generated changelog last")
    intro = text.removesuffix(c.changelog).strip()
    require(bool(intro) and c.changelog not in intro, "Missing overview or duplicate changelog")
    lines = intro.splitlines()
    require(
        lines[0].replace("\u2019", "'") == f"## What's new in {c.tag}",
        "Missing versioned overview heading",
    )
    overview = intro.split("\n### ", 1)[0].split("\n", 1)
    require(len(overview) == 2 and bool(overview[1].strip()), "Write an overview")
    require(
        not re.search(r"(?m)<!--|^[ ]{0,3}(?:```|~~~)|^(?: {4}|\t)\S", intro),
        "Use visible prose and tables",
    )
    linked = skill_links(c, intro)
    missing = c.added - linked
    require(not missing, f"Missing new skill links: {sorted(missing)}")
    rows = set()
    section = ""
    for line in lines:
        if line.startswith("### "):
            section = line[4:].strip()
        match = re.fullmatch(
            r"\|\s*\[`?[^\]]+\]\([^)]+/tree/[^/]+/([^)]+)\)\s*\|\s*([^|]+)\|", line
        )
        if match and section and match[2].strip():
            rows.add(match[1])
    for paragraph in overview[1].split("\n\n"):
        prose = re.sub(r"\[[^\]]+\]\([^)]+\)", "", paragraph)
        if re.search(r"[a-zA-Z]", prose) and not paragraph.lstrip().startswith("|"):
            rows.update(p for p in c.added if f"/tree/{c.tag}/{p})" in paragraph)
    require(
        c.added <= rows,
        f"Describe these skills in the overview or domain tables: {sorted(c.added - rows)}",
    )
    updates = re.search(r"(?ms)^### Updates to existing skills\n(.*?)(?=^### |\Z)", intro)
    if c.changed:
        require(
            bool(updates and (skill_links(c, updates[1]) & c.changed)),
            "Link at least one changed skill under Updates to existing skills",
        )
    for p in c.removed:
        require(f"`{p.split('/')[-1]}`" in intro, f"Explain migration from {p}")


def review(release_id: str, digest: str | None, inventory: bool = False) -> None:
    require(bool(re.fullmatch("[1-9][0-9]*", release_id)), "Expected a numeric draft ID")
    endpoint = f"releases/{release_id}"
    draft = api(endpoint)
    require(draft["draft"] and not draft["prerelease"], "Expected an unpublished stable draft")
    c = candidate(draft["target_commitish"], draft["tag_name"], api("releases/latest")["tag_name"])
    print(f"{c.previous} -> {c.tag} at {c.sha}")
    for kind, paths in (("New", c.added), ("Updated", c.changed), ("Removed", c.removed)):
        print(kind, *sorted(paths))
    if inventory:
        return
    body = draft["body"] or ""
    validate(c, body)
    payload = {
        "tag_name": c.tag,
        "target_commitish": c.sha,
        "body": body,
        "name": draft["name"],
        "draft": False,
        "prerelease": False,
    }
    expected = hashlib.sha256(
        json.dumps([release_id, payload], sort_keys=True).encode()
    ).hexdigest()
    if digest is None:
        print(draft["name"])
        print(body)
        print("Reviewed draft digest:", expected)
        return
    require(digest == expected, "Draft changed or incorrect digest. Review again.")
    require(
        os.environ.get("GITHUB_REF") == "refs/heads/main"
        and os.environ.get("GITHUB_REPOSITORY") == REPO,
        "Publish from the main workflow",
    )
    exists = bool(git("tag", "--list", c.tag))
    if exists:
        require(
            git("rev-parse", f"refs/tags/{c.tag}") == c.sha, "Existing tag targets another commit"
        )
    require(api(endpoint) == draft, "Draft changed during validation")
    if not exists:
        # Create only. A concurrent remote tag makes GitHub reject this request.
        ref = api("git/refs", {"ref": f"refs/tags/{c.tag}", "sha": c.sha}, "POST")
        require(ref["object"]["sha"] == c.sha, "Stop before publication. Tag mismatch.")
    require(api(f"git/ref/tags/{c.tag}")["object"]["sha"] == c.sha, "Remote tag mismatch")
    require(api(endpoint) == draft, "Draft changed after tag reservation")
    result = api(endpoint, payload)
    require(
        all(result.get(k) == v for k, v in payload.items()),
        "Check published release metadata immediately",
    )
    require(api(f"git/ref/tags/{c.tag}")["object"]["sha"] == c.sha, "Published tag mismatch")
    print(result["html_url"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("inventory").add_argument("release_id")
    sub.add_parser("check").add_argument("release_id")
    publish = sub.add_parser("publish")
    publish.add_argument("release_id")
    publish.add_argument("digest")
    args = parser.parse_args()
    try:
        review(args.release_id, getattr(args, "digest", None), args.action == "inventory")
    except ValueError as error:
        parser.error(str(error))

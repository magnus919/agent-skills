#!/usr/bin/env python3
"""Stage public skill snapshots and record advisory security scans."""

import argparse
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path, PurePosixPath
from typing import Any

SNYK = "snyk-agent-scan@0.6.8"
CISCO = "cisco-ai-skill-scanner==2.3.2"
SKILL_NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
SCORE_LABELS = {100: "low", 300: "medium", 600: "high", 1000: "critical"}
MAX_SKILLS = 10


def git(*args: str) -> bytes:
    return subprocess.run(["git", *args], check=True, stdout=subprocess.PIPE).stdout


def commit(ref: str) -> str:
    return git("rev-parse", "--verify", "--end-of-options", f"{ref}^{{commit}}").decode().strip()


def regular_files(revision: str) -> dict[PurePosixPath, str]:
    files = {}
    for entry in git("ls-tree", "-rz", revision).decode().split("\0"):
        if entry:
            metadata, path = entry.split("\t", 1)
            mode, _, oid = metadata.split()
            if mode in {"100644", "100755"}:
                files[PurePosixPath(path)] = oid
    return files


def canonical_root(path: PurePosixPath) -> bool:
    parts = path.parts
    return bool(
        (len(parts) == 1 or (len(parts) == 3 and parts[1] == "skills"))
        and all(SKILL_NAME.fullmatch(part) for part in parts)
    )


def owners(files: dict[PurePosixPath, str]) -> set[PurePosixPath]:
    return {
        path.parent for path in files if path.name == "SKILL.md" and canonical_root(path.parent)
    }


def changed_skills(base: str, head: str, roots: set[PurePosixPath]) -> list[PurePosixPath]:
    changed = git("diff", "--no-renames", "--name-only", "-z", base, head).decode().split("\0")
    return sorted({root for name in changed if (root := owning_skill(PurePosixPath(name), roots))})


def owning_skill(path: PurePosixPath, roots: set[PurePosixPath]) -> PurePosixPath | None:
    return next((parent for parent in path.parents if parent in roots), None)


def public_file(path: PurePosixPath) -> bool:
    # Only public skill materials are staged. Explicit SKILL.md targets also
    # keep scanner discovery out of project and host configuration.
    if any(part.startswith(".") for part in path.parts):
        return False
    if path.suffix.lower() in {".key", ".pem", ".p12", ".pfx", ".kdbx"}:
        return False
    if re.fullmatch(r"(?:.*[-_.])?mcp(?:[-_.]config)?\.(?:jsonc?|ya?ml|toml)", path.name.lower()):
        return False
    return len(path.parts) == 1 or path.parts[0] in {
        "assets",
        "examples",
        "references",
        "scripts",
        "templates",
    }


def stage(
    root: PurePosixPath,
    roots: set[PurePosixPath],
    files: dict[PurePosixPath, str],
    directory: Path,
) -> Path:
    target = directory / root.name
    for path, oid in files.items():
        if owning_skill(path, roots) == root and public_file(relative := path.relative_to(root)):
            output = target / relative
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_bytes(git("cat-file", "blob", oid))
    return target / "SKILL.md"


def parse_snyk(payload: str, skill: str) -> dict[str, Any]:
    [result] = json.loads(payload)["scan_path_responses"]
    if result.get("error") or result.get("server_risks"):
        raise ValueError("path failed or unexpected MCP discovery")
    [record] = result["skill_risks"]
    if record["name"] != skill or record.get("error"):
        raise ValueError("expected skill was not analyzed successfully")
    risks = record["risk_indexes"]
    return {
        "status": "findings" if risks else "clean",
        "findings": [
            {"indicator": name, "severity": SCORE_LABELS.get(risk["score"], "unmapped"), **risk}
            for name, risk in sorted(risks.items())
        ],
        "scanned_files": [file["name"] for file in record["files"]],
    }


def parse_cisco(payload: str, skill: str) -> dict[str, Any]:
    result = json.loads(payload)
    if result["skill_name"] != skill:
        raise ValueError("expected skill was not analyzed successfully")
    findings = result["findings"]
    if not isinstance(findings, list) or any(
        not isinstance(item.get("severity"), str) for item in findings
    ):
        raise ValueError("invalid findings")
    return {"status": "findings" if findings else "clean", "findings": findings}


def scan(command: list[str], target: Path, directory: Path, *, snyk: bool) -> dict[str, Any]:
    environment = {
        key: value
        for key, value in os.environ.items()
        if key in {"PATH", "HOME", "LANG", "LC_ALL", "UV_CACHE_DIR"}
    }
    if snyk:
        environment["SNYK_TOKEN"] = os.environ["SNYK_TOKEN"]
    try:
        result = subprocess.run(
            ["uvx", "--python", "3.13", *command],
            cwd=directory,
            env=environment,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            timeout=60,
            check=False,
        )
        if result.returncode:
            return {"status": "failed", "detail": f"scanner exited with status {result.returncode}"}
        parse = parse_snyk if snyk else parse_cisco
        return parse(result.stdout, target.parent.name)
    except subprocess.TimeoutExpired:
        return {"status": "failed", "detail": "scanner timed out"}
    except (OSError, KeyError, TypeError, ValueError, AttributeError) as error:
        return {
            "status": "failed",
            "detail": f"scanner unavailable or invalid result ({type(error).__name__})",
        }


def scan_snyk(target: Path, directory: Path) -> dict[str, Any]:
    if not os.environ.get("SNYK_TOKEN"):
        return {"status": "skipped", "detail": "SNYK_TOKEN unavailable"}
    config = directory / "empty.yaml"
    config.write_text("{}\n")
    command = [
        SNYK,
        "scan",
        "--json",
        "--config-file",
        str(config),
        "--storage-file",
        str(directory / "state"),
        str(target),
    ]
    return scan(command, target, directory, snyk=True)


def run_target(
    revision: str,
    files: dict[PurePosixPath, str],
    skills: list[PurePosixPath],
) -> list[dict[str, Any]]:
    results = []
    roots = owners(files)
    for root in skills:
        with tempfile.TemporaryDirectory(prefix="skill-security-") as directory:
            work = Path(directory)
            target = stage(root, roots, files, work)
            staged_files = sorted(
                str(path.relative_to(target.parent))
                for path in target.parent.rglob("*")
                if path.is_file()
            )
            cisco_command = [
                "--from",
                CISCO,
                "skill-scanner",
                "scan",
                str(target.parent),
                "--format",
                "json",
                "--policy",
                "balanced",
            ]
            results.append(
                {
                    "revision": revision,
                    "skill": str(root),
                    "staged_files": staged_files,
                    "cisco": scan(cisco_command, target, work, snyk=False),
                    "snyk": scan_snyk(target, work),
                }
            )
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True)
    parser.add_argument("--head", required=True)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--compare-magnus-mode", action="store_true")
    args = parser.parse_args()

    base, head = commit(args.base), commit(args.head)
    files = regular_files(head)
    skills = changed_skills(base, head, owners(files))
    report: dict[str, Any] = {
        "scanners": {"cisco": CISCO, "snyk": SNYK},
        "base": base,
        "head": head,
        "results": [],
    }
    if args.compare_magnus_mode:
        skill = [PurePosixPath("magnus-mode")]
        report["results"] = run_target(base, regular_files(base), skill) + run_target(
            head, files, skill
        )
    elif len(skills) > MAX_SKILLS:
        report.update(
            status="skipped", detail=f"{len(skills)} changed skills exceed cap of {MAX_SKILLS}"
        )
    elif not skills:
        report.update(
            status="skipped", detail="no changed canonical skills at the candidate revision"
        )
    else:
        report["results"] = run_target(head, files, skills)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    print_summary(report)


def print_summary(report: dict[str, Any]) -> None:
    lines = [
        f"Scanners: {CISCO}, {SNYK}",
        f"Base: {report['base']}",
        f"Candidate: {report['head']}",
    ]
    if "status" in report:
        lines.append(f"{report['status']}: {report['detail']}")
    for item in report["results"]:
        lines.append(f"{item['skill']} at {item['revision']}:")
        for scanner in report["scanners"]:
            result = item[scanner]
            severities = ", ".join(str(risk["severity"]) for risk in result.get("findings", []))
            detail = result.get("detail", severities)
            lines.append(f"  {scanner}: {result['status']} {detail}".rstrip())
    output = "\n".join(lines)
    print(output)
    if summary := os.environ.get("GITHUB_STEP_SUMMARY"):
        with Path(summary).open("a", encoding="utf-8") as stream:
            stream.write(f"## Advisory skill security scan\n\n```text\n{output}\n```\n")


if __name__ == "__main__":
    main()

"""Stage two Eve projects and retain the routing eval reports."""

import argparse
import hashlib
import json
import os
import signal
import shutil
import subprocess
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ASSET = ROOT / "agent-evals-and-observability" / "assets" / "skill-routing-pilot"
NEIGHBORS = ("data-engineering", "data-scientist")
CANDIDATE = "data-cleaning"


def stage_project(project: Path, names: tuple[str, ...]) -> None:
    shutil.copytree(ASSET, project)
    skills_dir = project / "agent" / "skills"
    skills_dir.mkdir()
    for name in names:
        shutil.copytree(
            ROOT / name, skills_dir / name,
            ignore=shutil.ignore_patterns("evals", "__pycache__", ".DS_Store"),
        )


def run_trial(project: Path, env: dict[str, str], repeats: int, report: Path) -> int:
    with report.with_suffix(".log").open("w", encoding="utf-8") as log:
        install_env = {key: value for key, value in env.items() if key != "ROUTING_LOCAL_API_KEY"}
        install = subprocess.run(
            ["npm", "install", "--no-package-lock", "--no-audit", "--no-fund"],
            cwd=project, env=install_env, stdout=log, stderr=subprocess.STDOUT, check=False,
        )
        if install.returncode:
            return install.returncode
        with report.open("w", encoding="utf-8") as output:
            evaluation = subprocess.run(
                ["node_modules/.bin/eve", "eval", "--strict", "--json", "--repeat", str(repeats)],
                cwd=project, env=env, stdout=output, stderr=log, check=False,
            )
    return evaluation.returncode


def summarize(report: Path) -> dict:
    """Describe observed results without counting absent event evidence as no load."""
    try:
        trials = json.loads(report.read_text(encoding="utf-8"))["results"]
    except (OSError, ValueError, KeyError, TypeError):
        return {"state": "missing-report", "cases": {}}

    cases = {}
    for trial in trials:
        case = cases.setdefault(trial["id"], [])
        result = trial.get("result") or {}
        events = result.get("events") or []
        terminal_events = [
            entry for entry in events
            if entry.get("type") == "turn.settled"
            and entry.get("data", {}).get("outcome") == "completed"
        ]
        calls = [
            entry["data"] for entry in events if entry.get("type") == "call.requested"
        ]
        settled = {
            entry["data"]["callId"]: entry["data"]["outcome"]
            for entry in events if entry.get("type") == "call.settled"
        }
        observed = {
            "trace": "observed" if terminal_events else "missing-or-incomplete",
            "skills": [
                {"name": call["capability"]["name"], "outcome": settled.get(call["callId"])}
                for call in calls if call["capability"]["kind"] == "skill"
            ],
            "tools": [
                call["capability"]["name"]
                for call in calls if call["capability"]["kind"] == "tool"
            ],
            "gates": [
                {"name": gate["name"], "passed": gate["passed"]}
                for gate in trial.get("assertions", [])
            ],
        }
        case.append(observed)
    return {"state": "observed", "cases": cases}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--work-root", type=Path, required=True, help="Existing scratch volume directory")
    parser.add_argument("--reports", type=Path, required=True, help="New directory for retained evidence")
    parser.add_argument("--model", help="Exact model ID returned by the selected provider")
    parser.add_argument("--local-api-port", type=int, help="Port of a local OpenAI-compatible server on 127.0.0.1")
    parser.add_argument("--local-context-tokens", type=int, help="Configured context tokens per local model slot")
    parser.add_argument("--repeats", type=int, default=3)
    parser.add_argument("--inject-collision", action="store_true", help="Offline negative control")
    args = parser.parse_args()
    if args.local_api_port is not None and (not args.model or not 1 <= args.local_api_port <= 65535):
        parser.error("--local-api-port requires --model and a port between 1 and 65535")
    if (args.local_api_port is None) != (args.local_context_tokens is None):
        parser.error("--local-api-port and --local-context-tokens must be used together")
    if args.local_context_tokens is not None and args.local_context_tokens < 1:
        parser.error("--local-context-tokens must be positive")
    if args.repeats < 1:
        parser.error("--repeats must be positive")
    if args.inject_collision and args.model:
        parser.error("--inject-collision is an offline control")
    args.reports.mkdir(parents=True)
    revision = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True,
    ).strip()
    skill_metadata = {
        name: hashlib.sha256((ROOT / name / "SKILL.md").read_bytes()).hexdigest()
        for name in (*NEIGHBORS, CANDIDATE)
    }
    result = {}
    roster = {"baseline": NEIGHBORS, "candidate": (*NEIGHBORS, CANDIDATE)}
    with tempfile.TemporaryDirectory(prefix="eve-routing-", dir=args.work_root) as scratch:
        root = Path(scratch)
        for arm, names in roster.items():
            project = root / "project"
            stage_project(project, names)
            env = os.environ.copy()
            env.pop("ROUTING_MODEL", None)
            env.pop("ROUTING_LOCAL_PORT", None)
            env.pop("ROUTING_LOCAL_CONTEXT_TOKENS", None)
            env.update(ROUTING_ARM=arm, ROUTING_CONTROL="", npm_config_cache=str(root / "cache"))
            if args.model:
                env["ROUTING_MODEL"] = args.model
            if args.local_api_port is not None:
                env["ROUTING_LOCAL_PORT"] = str(args.local_api_port)
                env["ROUTING_LOCAL_CONTEXT_TOKENS"] = str(args.local_context_tokens)
                env["NO_PROXY"] = "127.0.0.1"
                env["no_proxy"] = "127.0.0.1"
            if args.inject_collision and arm == "candidate":
                env["ROUTING_CONTROL"] = "collision"
            result[arm] = run_trial(project, env, args.repeats, args.reports / f"{arm}.json")
            shutil.rmtree(project)
    (args.reports / "run.json").write_text(
        json.dumps({
            "model": args.model,
            "provider": "loopback" if args.local_api_port else "gateway" if args.model else "eve-mock",
            "local_context_tokens": args.local_context_tokens,
            "catalog_revision": revision,
            "pilot_asset_hashes": {
                str(path.relative_to(ASSET)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in sorted(ASSET.rglob("*")) if path.is_file()
            },
            "skill_entry_hashes": skill_metadata,
            "offline_control": args.inject_collision,
            "repeats": args.repeats,
            "roster": roster,
            "exit_codes": result,
            "observations": {
                arm: summarize(args.reports / f"{arm}.json") for arm in roster
            },
        }, indent=2) + "\n",
        encoding="utf-8",
    )
    return int(any(result.values()))


def stop(_signal, _frame):
    raise KeyboardInterrupt


if __name__ == "__main__":
    signal.signal(signal.SIGTERM, stop)
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        raise SystemExit(130) from None

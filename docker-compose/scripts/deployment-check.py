"""Compare a trusted proposed Compose model with one project. No mutations."""
import argparse
import json
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--context", required=True)
    parser.add_argument("--project", required=True)
    parser.add_argument("--file", action="append", required=True)
    parser.add_argument("--profile", action="append", default=[])
    parser.add_argument("--env-file", action="append", default=[])
    args = parser.parse_args()

    def docker(*command):
        return subprocess.run(
            ["docker", "--context", args.context, *command],
            capture_output=True, text=True, check=True, timeout=45
        ).stdout.strip()

    flags = []
    for flag, values in [("--file", args.file), ("--profile", args.profile),
                         ("--env-file", args.env_file)]:
        for value in values:
            flags.extend([flag, value])
    model = json.loads(docker("compose", "-p", args.project, *flags,
                              "config", "--format", "json"))
    if model["name"] != args.project:
        raise ValueError("project mismatch")
    daemon = docker("info", "--format", "{{.ID}}")
    if not daemon:
        raise ValueError("unknown daemon")
    label = "com.docker.compose."
    ids = docker("ps", "-aq", "--no-trunc", "--filter",
                 "label=" + label + "project=" + args.project).splitlines()
    issues = set()
    expected = {}
    for name, spec in model["services"].items():
        mounts = []
        for mount in spec.get("volumes", []):
            kind = mount["type"]
            source = mount.get("source")
            if kind == "volume":
                if source:
                    source = model["volumes"][source]["name"]
                else:
                    issues.add(name + ": anonymous storage")
            if kind == "bind":
                issues.add(name + ": verify bind source on daemon")
            mounts.append([kind, source or "", mount["target"],
                           not mount.get("read_only", False)])
        image = spec.get("image")
        if not image or "@sha256:" not in image:
            issues.add(name + ": image digest unpinned")
        expected[name] = {"image": image, "mounts": sorted(mounts)}

    observed = []
    seen = set()
    if not ids:
        issues.add("no matching containers, confirm project and context")
    for cid in ids:
        item, = json.loads(docker("container", "inspect", cid))
        labels = item["Config"]["Labels"]
        if labels[label + "project"] != args.project:
            raise ValueError("project mismatch")
        name = labels[label + "service"]
        seen.add(name)
        mounts = sorted([m["Type"], m.get("Name") or m.get("Source", ""),
                         m["Destination"], m["RW"]] for m in item["Mounts"])
        image = item["Config"]["Image"]
        observed.append({"service": name, "id": cid, "image": image,
                         "image_id": item["Image"], "mounts": mounts,
                         "state": item["State"]["Status"]})
        if name not in expected:
            issues.add(name + ": unexpected service")
        else:
            if expected[name]["mounts"] != mounts:
                issues.add(name + ": mount change")
            if expected[name]["image"] != image:
                issues.add(name + ": image reference change")
        if not item["State"]["Running"]:
            issues.add(name + ": stopped")
    for name in expected.keys() - seen:
        issues.add(name + ": missing service")
    print(json.dumps({"context": args.context, "daemon": daemon,
                      "project": args.project, "owner": "unknown",
                      "expected": expected, "observed": observed,
                      "review": sorted(issues)}, sort_keys=True))
    return 1 if issues else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, subprocess.SubprocessError, ValueError, KeyError,
            TypeError, AttributeError):
        print("Inventory unavailable. Verify context, daemon, files and Docker versions privately.", file=sys.stderr)
        sys.exit(2)

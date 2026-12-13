"""Check purpose-specific question evidence and links."""

from ontology_io import cli, fields, index, load, names, require, string


def check(suite):
    """Check a development trace manifest without grading its answers."""
    data = load(suite, "terms mappings tests questions")
    terms = set(names(data["terms"]))
    mappings = set(names(data["mappings"], True))
    tests = set(names(data["tests"], True))
    rows = index(data["questions"])
    used = set()
    issues = []
    for key, row in rows.items():
        kind = string(row.get("purpose"))
        common = "id owner purpose question terms supersedes "
        if kind == "scoping":
            fields(row, common + "capability")
            string(row["capability"])
        elif kind in ("relationship", "foundational", "metaproperty"):
            fields(row, common + "witness decision reviewer")
            for field in ("witness", "decision", "reviewer"):
                string(row[field])
        else:
            require(kind == "validating", "unknown purpose")
            fields(row, common + "parent mapping exemption test expectation split")
            require(row["split"] == "development", "keep protected cases outside the author suite")
            if rows.get(string(row["parent"]), {}).get("purpose") != "scoping":
                issues.append([key, "scope"])
            if row["mapping"] is None:
                string(row["exemption"])
            else:
                require(row["exemption"] is None, "mapping and exemption conflict")
                if string(row["mapping"]) not in mappings:
                    issues.append([key, "mapping"])
            test = string(row["test"])
            if test not in tests:
                issues.append([key, "test"])
            used.add(test)
            string(row["expectation"])
        string(row["owner"])
        string(row["question"])
        if not set(names(row["terms"])) <= terms:
            issues.append([key, "terms"])
    done = set()
    for key in rows:
        seen = set()
        current = key
        while current is not None and current not in done:
            if current not in rows or current in seen:
                issues.append([key, "broken or cyclic supersession"])
                break
            seen.add(current)
            nxt = rows[current]["supersedes"]
            current = None if nxt is None else string(nxt)
        done.update(seen)
    orphan = sorted(tests - used)
    return not issues and not orphan, {
        "questions": len(rows),
        "issues": issues,
        "orphan_tests": orphan,
        "semantic_review": "unassessed",
    }


if __name__ == "__main__":
    raise SystemExit(cli(check, {"suite": "version 1 question suite JSON"}))

"""Exercise the bundled dispatch example on asserted triples only."""

from ontology_io import ROOT, cli, read, require


def run(case):
    """Run fixed local handover queries using RDFLib 7.6.0."""
    require(case == "handover", "only handover is bundled")
    import rdflib
    from rdflib import XSD, Graph, Literal, URIRef

    require(rdflib.__version__ == "7.6.0", "requires rdflib==7.6.0")
    base = "https://example.org/service/"
    graph = Graph().parse(data=read(ROOT / "assignments.ttl"), format="turtle")
    query = read(ROOT / "handover.rq")
    results = {}

    def check(name, day, expect, q=query):
        values = sorted(
            row.provider
            for row in graph.query(q, initBindings={"day": Literal(day, datatype=XSD.date)})
        )
        results[name] = {
            "providers": [str(v) for v in values],
            "matched": values == [URIRef(base + v) for v in expect],
        }

    check("before", "2025-12-31", ["North"])
    check("handover", "2026-01-01", ["South"])
    check("expiry", "2027-01-01", [])
    check("mutant", "2026-01-01", ["North", "South"], query.replace("?day < ?e", "?day <= ?e"))
    check("missing", "2026-01-01", ["UnknownEnd"], read(ROOT / "missing.rq"))
    graph.parse(data=read(ROOT / "overlap.ttl"), format="turtle")
    check("overlap", "2026-01-01", ["Backup", "South"])
    return all(r["matched"] for r in results.values()), {
        "cases": results,
        "reasoning": "unassessed",
        "shapes": "unassessed",
    }


if __name__ == "__main__":
    raise SystemExit(cli(run, {"case": "handover"}))

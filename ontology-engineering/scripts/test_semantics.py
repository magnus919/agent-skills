"""Optional integration checks. See references/evaluation.md for the pinned environment."""

import shutil
import tempfile
import unittest
from importlib.util import find_spec
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "fixtures"


@unittest.skipUnless(find_spec("rdflib") and find_spec("pyshacl"), "requires RDFLib and pySHACL")
class ShapeTests(unittest.TestCase):
    def test_focus_and_violation(self):
        from pyshacl import validate
        from rdflib import RDF, SH, Graph, Namespace

        ex = Namespace("https://example.org/service/")
        data = Graph().parse(HERE / "assignments.ttl")
        shapes = Graph().parse(HERE / "shape.ttl")
        self.assertEqual(set(data.subjects(ex.asset)), {ex.a, ex.b, ex.c, ex.d})
        ok, report, _ = validate(data, shacl_graph=shapes, inference="none")
        self.assertFalse(ok)
        violations = [
            (
                report.value(r, SH.focusNode),
                report.value(r, SH.resultPath),
                report.value(r, SH.sourceConstraintComponent),
            )
            for r in report.subjects(RDF.type, SH.ValidationResult)
        ]
        self.assertEqual(violations, [(ex.c, ex.end, SH.MinCountConstraintComponent)])
        data.remove((ex.c, None, None))
        self.assertTrue(validate(data, shacl_graph=shapes, inference="none")[0])
        data.set((ex.a, ex.start, data.value(ex.a, ex.end)))
        self.assertFalse(validate(data, shacl_graph=shapes, inference="none")[0])
        shapes.remove((ex.AssignmentShape, SH.targetSubjectsOf, None))
        shapes.add((ex.AssignmentShape, SH.targetClass, ex.Assignment))
        self.assertFalse(list(data.subjects(RDF.type, ex.Assignment)))
        self.assertTrue(validate(data, shacl_graph=shapes, inference="none")[0])


@unittest.skipUnless(
    find_spec("rdflib") and find_spec("owlready2") and shutil.which("java"),
    "requires RDFLib, Owlready2 and Java",
)
class LogicTests(unittest.TestCase):
    def test_empty_vs_inconsistent(self):
        from owlready2 import OwlReadyInconsistentOntologyError, World, sync_reasoner
        from rdflib import Graph

        g = Graph().parse(HERE / "empty-class.ttl")
        for instance in (False, True):
            if instance:
                g.parse(HERE / "instance.ttl")
            with tempfile.TemporaryDirectory() as folder:
                file = Path(folder) / "case.nt"
                g.serialize(destination=file, format="nt", encoding="utf-8")
                world = World()
                self.addCleanup(world.close)
                world.get_ontology(file.as_uri()).load(only_local=True, format="ntriples")
                if instance:
                    with self.assertRaises(OwlReadyInconsistentOntologyError):
                        sync_reasoner(world, debug=0)
                else:
                    sync_reasoner(world, debug=0)
                    self.assertIn(
                        "https://example.org/service/Impossible",
                        {c.iri for c in world.inconsistent_classes()},
                    )


if __name__ == "__main__":
    unittest.main()

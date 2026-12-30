from queue import Queue
from unittest.mock import Mock
import runpy
import unittest
from pathlib import Path

probe = runpy.run_path(str(Path(__file__).with_name("probe.py")))
verdict = probe["verdict"]
validate_report = probe["validate_report"]


class ProbeTest(unittest.TestCase):
    def test_browser_exit(self):
        child = Mock()
        child.poll.return_value = 7
        with self.assertRaisesRegex(ValueError, "status 7"):
            probe["wait_report"](child, Queue())

    def test_contract(self):
        valid = dict(secure=True, registered=True, tools=["find_shelf", "lookup_shelf"],
                     result={"shelf": 9}, removed=True)
        self.assertTrue(verdict(valid))
        self.assertTrue(verdict(dict(valid, result='{"shelf":9}')))
        for invalid in [None, [], dict(valid, tools=None), dict(valid, tools=["a", 1]),
                        dict(valid, tools="find_shelf lookup_shelf"),
                        *(dict(valid, **{k:"false"}) for k in ("secure","registered","removed"))]:
            with self.assertRaises(ValueError):
                validate_report(invalid)
            self.assertFalse(verdict(invalid))
        self.assertFalse(verdict(dict(valid, result="[" * 3000 + "]" * 3000)))
        for key in valid:
            self.assertFalse(verdict({k:v for k,v in valid.items() if k != key}))
        for change in [dict(result="bad"), dict(result={"shelf": 7}),
                       dict(error="abort"), dict(tools=["lookup_shelf"]), dict(removed=False)]:
            self.assertFalse(verdict(dict(valid, **change)))


if __name__ == "__main__":
    unittest.main()

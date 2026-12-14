from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import pytest


@pytest.fixture
def record():
    return {
        "schema_version": 1,
        "id": "A1",
        "parent": "root",
        "claim": "cart",
        "operation": "local-patch",
        "policy": "local-v1",
        "rule": "r1",
        "observed": "2025-01-01T00:00:00Z",
        "ingested": "2025-01-02T00:00:00Z",
        "inputs": {"app": "c1", "service": "s1"},
        "requirements": [
            {
                "id": "pair",
                "check": "28",
                "class": "mandatory",
                "inputs": ["app", "service"],
                "rationale": "totals",
            }
        ],
        "observations": [
            {
                "id": "O1",
                "requirement": "pair",
                "result": "failed",
                "reference": "receipt1",
                "collector": "sam",
                "expiry": "2099-01-01T00:00:00Z",
            }
        ],
        "findings": [],
        "decisions": [],
    }


@pytest.fixture(scope="session")
def rr():
    spec = spec_from_file_location("readiness", Path(__file__).with_name("readiness.py"))
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

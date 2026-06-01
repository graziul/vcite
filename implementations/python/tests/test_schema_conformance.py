"""JSON Schema conformance tests (schema/vcite.schema.json).

These tests close a coverage gap: prior to this file, no test validated any
object against the canonical JSON Schema, which is how the `captured_by` enum
drifted out of sync with SPEC §4.1 (FROZEN: author | tool | model). They run
the `object_vectors` block of test-suite/vectors.yaml — full VCITE objects
that exercise object-level metadata (notably `captured_by`) that does not
enter the hash — against both the schema and the data model.
"""

import json
from pathlib import Path

import jsonschema
import pytest
import yaml

from vcite.models import VCiteCitation

ROOT = Path(__file__).resolve().parents[3]
SCHEMA_PATH = ROOT / "schema" / "vcite.schema.json"
VECTORS_PATH = ROOT / "test-suite" / "vectors.yaml"

with open(SCHEMA_PATH) as f:
    SCHEMA = json.load(f)
with open(VECTORS_PATH) as f:
    OBJECT_VECTORS = yaml.safe_load(f)["object_vectors"]

_IDS = [v["id"] for v in OBJECT_VECTORS]


class TestCapturedByEnum:
    """The schema enum MUST equal the FROZEN SPEC §4.1 enumeration."""

    def test_enum_matches_frozen_spec(self):
        enum = SCHEMA["properties"]["captured_by"]["enum"]
        assert enum == ["author", "tool", "model"], (
            "schema/vcite.schema.json captured_by enum must match the FROZEN "
            f"SPEC §4.1 values [author, tool, model]; got {enum}"
        )


def test_captured_by_tool_object_validates():
    """Regression (interop gate): the schema MUST accept captured_by 'tool'.

    Before the fix, the enum was ['author', 'model'] and this object was
    rejected with "'tool' is not one of ['author', 'model']".
    """
    ov1 = next(v for v in OBJECT_VECTORS if v["id"] == "OV1")
    assert ov1["object"]["captured_by"] == "tool"
    jsonschema.validate(instance=ov1["object"], schema=SCHEMA)


@pytest.mark.parametrize("vec", OBJECT_VECTORS, ids=_IDS)
class TestObjectVectors:
    """Every object vector validates against the schema and the model."""

    def test_validates_against_schema(self, vec):
        jsonschema.validate(instance=vec["object"], schema=SCHEMA)

    def test_roundtrips_through_model(self, vec):
        obj = vec["object"]
        c = VCiteCitation.from_dict(obj)
        assert c.captured_by == obj["captured_by"]
        assert c.verify() is True, f"{vec['id']}: hash does not match text"
        assert c.conformance_level == vec["expected_conformance"], (
            f"{vec['id']}: expected L{vec['expected_conformance']}, "
            f"got L{c.conformance_level}"
        )

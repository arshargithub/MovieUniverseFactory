"""Dataset invariants using synthetic human declarations, never real art gold."""
import copy
import hashlib
import json
from pathlib import Path

import pytest

from movie_factory.calibration_set487 import blind_packet, label_target, validate


@pytest.fixture
def sample(tmp_path):
    image = tmp_path / "example.dat"
    image.write_bytes(b"synthetic image fixture, not perceptual evidence")
    record = {"path": image.name, "sha256": hashlib.sha256(image.read_bytes()).hexdigest()}
    case = {"id": "X", "family": "fixture", "split": "candidate", "reviewer_exposed": False,
            "source_kind": "authored_render", "domain": "anatomy_only",
            "media": [{**record, "view": "revealing"}],
            "claims": {"thumb_web": {"visibility": "clear"}},
            "source": {"rights": "CC-BY-4.0", "url": "https://example.invalid/fixture", "credit": "Synthetic fixture",
                       "evidence": [record]}, "label": {"status": "PENDING", "verdicts": {}}}
    return {"schema": 1, "qualification": "UNQUALIFIED", "cases": [case]}, tmp_path, record


def human(case, record):
    case["label"] = {"status": "DIRECTOR_BOUND", "actor": "Director", "target": label_target(case),
                     "verdicts": {"thumb_web": "PASS"}, "basis": "Synthetic human record, not a real Director decision",
                     "quote": "SYNTHETIC YES, no actual human acceptance",
                     "evidence": [record]}


def test_pending_set_is_structurally_valid_not_qualified(sample):
    data, root, _ = sample
    report = validate(data, root)
    assert report["pending_director_labels"] == ["X"]
    assert report["qualification"] == "UNQUALIFIED"
    with pytest.raises(ValueError, match="freeze human labels"):
        blind_packet(data, root)


@pytest.mark.parametrize("rights", ["CC-BY-NC-4.0", "unknown", "free download"])
def test_free_is_not_usable_rights(sample, rights):
    data, root, _ = sample
    data["cases"][0]["source"]["rights"] = rights
    with pytest.raises(ValueError, match="rights"):
        validate(data, root)


def test_pending_cannot_have_gold(sample):
    data, root, _ = sample
    data["cases"][0]["label"]["verdicts"] = {"thumb_web": "PASS"}
    with pytest.raises(ValueError, match="pending"):
        validate(data, root)


@pytest.mark.parametrize("visibility", ["hidden", "partial"])
def test_hidden_or_partial_pass_rejected(sample, visibility):
    data, root, record = sample
    c = data["cases"][0]
    c["claims"]["thumb_web"]["visibility"] = visibility
    human(c, record)
    with pytest.raises(ValueError, match="cannot earn PASS"):
        validate(data, root)


def test_case_scope_change_invalidates_human_label(sample):
    data, root, record = sample
    c = data["cases"][0]
    human(c, record)
    c["media"][0]["view"] = "intended"
    with pytest.raises(ValueError, match="exact target"):
        validate(data, root)


@pytest.mark.parametrize("field,value", [("source_kind", "native_render"), ("domain", "same_film")])
def test_domain_relabelling_invalidates_label(sample, field, value):
    data, root, record = sample
    c = data["cases"][0]
    human(c, record)
    c[field] = value
    with pytest.raises(ValueError, match="exact target"):
        validate(data, root)


def test_family_split_leakage(sample):
    data, root, _ = sample
    other = copy.deepcopy(data["cases"][0])
    other.update(id="Y", split="holdout")
    data["cases"].append(other)
    with pytest.raises(ValueError, match="family split"):
        validate(data, root)


def test_duplicate_image_is_not_independent_family(sample):
    data, root, _ = sample
    other = copy.deepcopy(data["cases"][0])
    other.update(id="Y", family="supposedly-independent")
    data["cases"].append(other)
    with pytest.raises(ValueError, match="duplicate image"):
        validate(data, root)


def test_exposed_family_not_holdout(sample):
    data, root, _ = sample
    data["cases"][0].update(split="holdout", reviewer_exposed=True)
    with pytest.raises(ValueError, match="exposed lineage"):
        validate(data, root)


def test_multiple_views_one_family_and_scan_not_film_positive(sample):
    data, root, record = sample
    c = data["cases"][0]
    c.update(source_kind="scan_render", domain="same_film")
    c["media"].append({**record, "view": "intended"})
    human(c, record)
    result = validate(data, root)
    assert result["confirmed_positive_families"]["thumb_web"] == 1
    assert result["confirmed_same_film_families"]["thumb_web"] == 0
    assert result["qualification"] == "UNQUALIFIED"


def test_blind_packet_omits_oracle_and_provenance(sample):
    data, root, record = sample
    human(data["cases"][0], record)
    packet = json.dumps(blind_packet(data, root))
    for forbidden in ("PASS", "Director", "Synthetic", "example.invalid", "example.dat", "family", "basis"):
        assert forbidden not in packet
    assert record["sha256"] in packet


def test_agent_record_cannot_be_used_as_frozen_human_label(sample):
    data, root, record = sample
    human(data["cases"][0], record)
    data["cases"][0]["label"]["status"] = "PROVISIONAL"
    with pytest.raises(ValueError, match="freeze human labels"):
        blind_packet(data, root)


def test_stale_binding_rejected(sample):
    data, root, _ = sample
    (root / "example.dat").write_bytes(b"changed")
    with pytest.raises(ValueError, match="stale evidence"):
        validate(data, root)


def test_escape_rejected(sample):
    data, root, _ = sample
    data["cases"][0]["media"][0]["path"] = "../outside"
    with pytest.raises(ValueError, match="missing or escaping"):
        validate(data, root)


def test_real_curated_set_still_has_no_confirmed_positives():
    root = Path(__file__).resolve().parents[1]
    data = json.loads((root / "results/review487-acceptance-set/manifest.json").read_text())
    result = validate(data, root)
    assert len(data["cases"]) == 8
    assert result["pending_director_labels"] == ["H21", "H64", "H38"]
    assert not any(result["confirmed_positive_families"].values())
    with pytest.raises(ValueError, match="freeze human labels"):
        blind_packet(data, root)

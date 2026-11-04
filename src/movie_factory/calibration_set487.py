"""Offline curation checks. No inference, artistic qualification or label mutation.

Labels and visibility are human/curator assertions, not computer-vision findings.
This checker validates their bindings and separates their scope; it cannot verify
Director identity, the truth of an observation, or third-party ownership.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

CRITERIA = ("thumb_web", "finger_roots", "enclosure", "wrist")
KINDS = {"scan_render", "authored_render", "native_render", "photo"}
SPLITS = {"candidate", "regression", "holdout"}


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def binding(root, record):
    path = (root / record["path"]).resolve()
    if not path.is_relative_to(root.resolve()) or not path.is_file():
        raise ValueError("missing or escaping evidence")
    if hashlib.sha256(path.read_bytes()).hexdigest() != record["sha256"]:
        raise ValueError("stale evidence")


def label_target(case):
    """The exact images and criteria a future human decision must cover."""
    return digest({k: case[k] for k in ("id", "family", "source_kind", "domain", "source", "media", "claims")})


def validate(data, root):
    if data.get("schema") != 1 or data.get("qualification") != "UNQUALIFIED":
        raise ValueError("curation is not a qualification route")
    ids, family_splits, family_exposure, image_families = set(), {}, {}, {}
    confirmed = {c: set() for c in CRITERIA}
    film_confirmed = {c: set() for c in CRITERIA}
    pending = []
    for case in data["cases"]:
        cid, family, split = case["id"], case["family"], case["split"]
        if cid in ids or split not in SPLITS or case["source_kind"] not in KINDS:
            raise ValueError("invalid or duplicate case")
        ids.add(cid)
        if family_splits.setdefault(family, split) != split:
            raise ValueError("family split leakage")
        family_exposure[family] = family_exposure.get(family, False) or case["reviewer_exposed"]
        source = case["source"]
        if source["rights"] not in {"CC-BY-4.0", "CC-BY-3.0", "project-private", "inherited-private"}:
            raise ValueError("rights not admitted for this private reference set")
        if not source.get("credit") or not source.get("url") or not source.get("evidence"):
            raise ValueError("source or rights evidence missing")
        for ref in source["evidence"]:
            binding(root, ref)
        if not case["media"] or not case["claims"]:
            raise ValueError("empty evidence or claim scope")
        for media in case["media"]:
            binding(root, media)
            if media["view"] not in {"revealing", "intended", "context"}:
                raise ValueError("unknown evidence role")
            if image_families.setdefault(media["sha256"], family) != family:
                raise ValueError("duplicate image across supposedly independent families")
        if set(case["claims"]) - set(CRITERIA):
            raise ValueError("unknown criterion")
        label = case["label"]
        if label["status"] not in {"PENDING", "PROVISIONAL", "DIRECTOR_BOUND", "HISTORICAL"}:
            raise ValueError("unknown label authority")
        if label["status"] == "PENDING":
            if label.get("verdicts"):
                raise ValueError("pending labels cannot be gold")
            pending.append(cid)
        else:
            if not label.get("basis") or not label.get("evidence"):
                raise ValueError("unbound label")
            for ref in label["evidence"]:
                binding(root, ref)
            if set(label["verdicts"]) != set(case["claims"]):
                raise ValueError("label scope mismatch")
        for criterion, claim in case["claims"].items():
            if claim["visibility"] not in {"clear", "partial", "hidden"}:
                raise ValueError("invalid visibility")
            verdict = label.get("verdicts", {}).get(criterion)
            if verdict not in {None, "PASS", "FAIL", "NOT_RUN"}:
                raise ValueError("unknown verdict")
            if verdict == "PASS" and claim["visibility"] != "clear":
                raise ValueError("hidden/partial evidence cannot earn PASS")
            if label["status"] == "DIRECTOR_BOUND":
                if label.get("target") != label_target(case) or label.get("actor") != "Director" or not label.get("quote"):
                    raise ValueError("Director label does not bind the exact target")
                if verdict == "PASS":
                    confirmed[criterion].add(family)
                    if case["domain"] == "same_film" and case["source_kind"] in {"authored_render", "native_render"}:
                        film_confirmed[criterion].add(family)
    if any(case["split"] == "holdout" and family_exposure[case["family"]] for case in data["cases"]):
        raise ValueError("exposed lineage cannot be a holdout")
    return {"structural_validation": "PASS", "qualification": "UNQUALIFIED",
            "pending_director_labels": pending,
            "confirmed_positive_families": {c: len(v) for c, v in confirmed.items()},
            "confirmed_same_film_families": {c: len(v) for c, v in film_confirmed.items()},
            "limits": ["No model calls authorized or made by this checker.",
                       "No semantic, rights, identity or artistic truth is machine-certified.",
                       "No accuracy estimate or production profile promotion."]}


def blind_packet(data, root, *, include_regressions=False):
    """Opaque lookup-only transport spec; no label, author, URL, rationale or path.

    This is not a runtime dispatcher. A future authorized caller must resolve the
    bytes locally and separately declare a prompt and budget, using existing485.
    """
    validate(data, root)
    selected = [c for c in data["cases"] if include_regressions or c["split"] != "regression"]
    if any(c["label"]["status"] not in {"DIRECTOR_BOUND", "HISTORICAL"} for c in selected):
        raise ValueError("freeze human labels before constructing a blind test")
    return {"cases": [{"id": c["id"], "media": [{"sha256": m["sha256"], "view": m["view"]} for m in c["media"]],
                       "criteria": list(c["claims"])} for c in selected]}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("manifest", type=Path)
    p.add_argument("--root", type=Path, default=Path.cwd())
    args = p.parse_args()
    try:
        print(json.dumps(validate(json.loads(args.manifest.read_text()), args.root), indent=2))
    except (KeyError, TypeError, ValueError) as exc:
        p.exit(2, f"invalid calibration curation: {exc}\n")


if __name__ == "__main__":
    main()

"""Rebuild the local487curation artifacts from inspected, preserved source files.

No download, inference, human-label entry, native operation or qualification.
"""
import hashlib
import html
import json
from pathlib import Path

from movie_factory.calibration_set487 import label_target, validate

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/review487-acceptance-set"


def bind(path):
    return {"path": path, "sha256": hashlib.sha256((ROOT / path).read_bytes()).hexdigest()}


def write(name, value):
    (OUT / name).write_text(json.dumps(value, indent=2) + "\n")


def main():
    if (OUT / "manifest.json").exists():
        raise SystemExit("Refusing to overwrite a curated/frozen manifest. Preserve revisions separately.")
    rows = json.loads((OUT / "sources/rendered-candidates.json").read_text()) + json.loads((OUT / "sources/further-rendered-candidates.json").read_text())
    sources = {r["id"]: r for r in rows}
    specs = [
        ("H21", "lincoln", "A · Closed grip on a broom handle", {"thumb_web": "clear", "finger_roots": "clear", "enclosure": "partial", "wrist": "hidden"},
         "Inspect the visible thumb/finger relationship and rounded digit transitions. The rear contact is hidden; the wrist is cut off. Bronze bumps, scan seams and surface finish are outside this test.",
         "Candidate positive for visible thumb/web and finger form only; no wrist or full contact PASS."),
        ("H64", "artist", "B · Hand holding a paint tube", {"thumb_web": "clear", "finger_roots": "clear", "enclosure": "partial", "wrist": "hidden"},
         "Inspect the visible bent thumb and finger stack. Ignore rough scan texture and the ragged wrist cutoff. Hidden contact and wrist attachment cannot be judged.",
         "Candidate positive for visible thumb/web and finger form only; not a film-ready skin/material target."),
        ("H38", "racket", "C · Different legitimate grip", {"thumb_web": "partial", "finger_roots": "partial", "enclosure": "partial", "wrist": "clear"},
         "Inspect only whether the visible hand-to-forearm transition is credible. The thumb extends along a racket handle: this is not the closed-thumb pose requested for the spear.",
         "Candidate wrist positive and brief-fit contrast. Do not mistake a different plausible grip for defective anatomy."),
    ]
    cases = []
    for cid, name, title, visibility, note, recommendation in specs:
        src = sources[name]
        cases.append({"id": cid, "family": f"source-{name}", "split": "candidate", "reviewer_exposed": False,
                      "source_kind": "scan_render", "domain": "anatomy_only", "title": title,
                      "source": {"url": src.get("model_url", src.get("url")), "credit": src["author"],
                                 "rights": "CC-BY-4.0", "license_url": src["license"]["url"],
                                 "evidence": [bind(f"results/review487-acceptance-set/sources/{name}-metadata.json")]},
                      "media": [{**bind(f"results/review487-acceptance-set/sources/{name}-grip.jpg"), "view": "revealing"}],
                      "claims": {k: {"visibility": v} for k, v in visibility.items()},
                      "label": {"status": "PENDING", "verdicts": {}}, "curator_recommendation": recommendation,
                      "review_note": note, "excluded": ["film style", "motion", "hidden surfaces", "surface polish"]})
    oracle = json.loads((ROOT / "results/review485-boundary/screen-oracle.json").read_text())["cases"]
    images = {Path(i["path"]).stem: i for i in json.loads((ROOT / "results/review485-boundary/screen-images.json").read_text())}
    for cid in ("C17", "C84", "C52", "C09", "C31"):
        criteria = ["thumb_web", "finger_roots", "enclosure", "wrist"]
        if cid == "C09":
            criteria = ["wrist", "finger_roots"]
        verdict = oracle[cid]["expected"]
        cells = {c: "NOT_RUN" for c in criteria}
        if cid in {"C17", "C84"}:
            cells.update(thumb_web="FAIL", finger_roots="FAIL")
        elif cid in {"C09", "C31"}:
            cells = {c: verdict for c in criteria}
        cases.append({"id": cid, "family": "nihang-native-lineage" if cid in {"C17", "C84", "C52"} else "physical-reference-lineage",
                      "split": "regression", "reviewer_exposed": True,
                      "source_kind": "native_render" if cid in {"C17", "C84", "C52"} else "photo",
                      "domain": "same_film" if cid in {"C17", "C84", "C52"} else "anatomy_only",
                      "source": {"rights": "inherited-private", "url": "local:results/review485-boundary/screen-provenance.json",
                                 "credit": "Existing485bound diagnostic reference; no redistribution or new transmission authority.",
                                 "evidence": [bind("results/review485-boundary/screen-provenance.json")]},
                      "media": [{**images[cid], "view": "context" if cid == "C52" else "revealing"}],
                      "claims": {c: {"visibility": "hidden" if cid == "C52" else "clear"} for c in criteria},
                      "label": {"status": "HISTORICAL", "actor": "Director483" if cid == "C17" else "prior-curated-control",
                                "basis": oracle[cid]["basis"], "verdicts": cells, "legacy_case_verdict": verdict,
                                "evidence": [bind("results/review485-boundary/screen-oracle.json"), bind("results/review486-astra-diagnostic/assessment.json")]},
                      "excluded": ["independent generalization estimate", "new Director positive acceptance"]})
    # Original case verdicts are retained separately; don't infer a failed wrist
    # from a failed grasp. Additional cell expectations are weak curator labels.
    for c in cases[3:]:
        c["label"]["scope_note"] = "Original case-level disposition retained; cells are curator-scoped expectations from485/486observations, not independent Director per-criterion gold."
    data = {"schema": 1, "qualification": "UNQUALIFIED", "authority": bind("results/review487-acceptance-set/DIRECTOR487.md"),
            "policy": "Private source-paired curation only. No model-call, donor trial, acceptance-profile or native-edit authority.",
            "cases": cases}
    for c in cases[:3]:
        c["requested_label_target"] = label_target(c)
    report = validate(data, ROOT)
    write("manifest.json", data)
    write("validation.json", report)
    slides = []
    for c in cases[:3]:
        slides.append({"title": c["title"], "image": "sources/" + Path(c["media"][0]["path"]).name,
                       "note": c["review_note"], "credit": c["source"]["credit"], "url": c["source"]["url"],
                       "scope": c["curator_recommendation"], "position": "55% 50%"})
    slides.append({"title": "D · Current rejected hand — retained comparison", "image": "../review485-boundary/screen-media/C17.png",
                   "note": "Director483 rejected this hand. The upper digit widens into a wedge, the thumb/index web is unclear and the fingers form broad nested hooks. Sol falsely passed it; the bounded Astra diagnostic rejected it.",
                   "credit": "Movie Factory, current rejected451/482hand", "url": "../review486-astra-diagnostic/REPORT.md",
                   "scope": "Known negative regression only. Not a new candidate or production pass.", "position": "50% 50%"})
    template = '''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>487 · Hand acceptance examples</title>
<style>body{margin:0;background:#171c23;color:#eceff4;font:16px system-ui}main{max-width:1100px;margin:auto;padding:18px}h1{font-size:22px;margin:0 0 8px}p{line-height:1.4;margin:8px 0}.muted{color:#b5c3d3}nav{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0}button,a{color:inherit}button{background:#273543;border:1px solid #60768d;padding:9px 14px;border-radius:7px;cursor:pointer}button[aria-current=true]{background:#536b83}figure{margin:0;background:#444;position:relative;overflow:hidden;height:min(49vh,470px)}img{display:block;width:100%;height:100%;object-fit:contain;cursor:zoom-in}figure.zoom img{object-fit:cover;transform:scale(1.28);cursor:zoom-out}h2{font-size:18px;margin:8px 0}footer{border-top:1px solid #4b5d70;margin-top:12px;padding-top:8px}.scope{color:#e9d39f}a{color:#a9d8ff}@media(max-width:600px){main{padding:12px}figure{height:39vh}}</style>
<main><h1>Hand-form calibration · examples for your judgment</h1><p class="muted">A–C are 3D scans, not photographs or film-style approvals. Judge only the visible anatomy described below. No new reviewer has seen them. Original source images are preserved.</p><nav id="tabs"></nav><h2 id="title"></h2><figure id="figure"><img id="picture" alt=""></figure><p class="muted">Click the image to enlarge; use ← / → or the buttons to compare. <a id="original" target="_blank">Open full source image</a></p><p id="note"></p><p class="scope" id="scope"></p><p class="muted" id="credit"></p><footer><p><b>Decision:</b> A and B — do the visible thumb/finger forms look anatomically credible? C — does the wrist transition look credible? “Yes”, “no”, or “cannot judge” for each is enough. Explain any visible objection.</p><p class="muted">Your response will bind only these images and named visible criteria. It does not approve the material, cut-off wrists, hidden contact, animation or our film’s style. The acceptance profile stays UNQUALIFIED. Next: record labels, then define a bounded reviewer test only if useful coverage exists; no automatic inference or modelling.</p></footer></main>
<script>const slides=__SLIDES__;let at=0;const el=id=>document.getElementById(id);function show(i){at=(i+slides.length)%slides.length;const s=slides[at];for(const k of ['title','note','scope'])el(k).textContent=s[k];el('picture').src=s.image;el('picture').alt=s.title;el('picture').style.objectPosition=s.position;el('original').href=s.image;el('credit').replaceChildren(document.createTextNode('Source: '+s.credit+' · '));const a=document.createElement('a');a.href=s.url;a.target='_blank';a.rel='noopener';a.textContent='source and credit';el('credit').append(a);el('figure').classList.remove('zoom');[...el('tabs').children].forEach((b,n)=>b.setAttribute('aria-current',n===at?'true':'false'));}slides.forEach((s,i)=>{let b=document.createElement('button');b.textContent=s.title.split(' · ')[0];b.onclick=()=>show(i);el('tabs').append(b)});el('picture').onclick=()=>el('figure').classList.toggle('zoom');addEventListener('keydown',e=>{if(e.key==='ArrowRight')show(at+1);if(e.key==='ArrowLeft')show(at-1)});show(0);</script></html>'''
    (OUT / "review.html").write_text(template.replace("__SLIDES__", json.dumps(slides).replace("<", "\\u003c")))
    print(json.dumps({"cases": len(cases), "new_families": 3, "pending": report["pending_director_labels"], "qualification": report["qualification"]}))


if __name__ == "__main__":
    main()

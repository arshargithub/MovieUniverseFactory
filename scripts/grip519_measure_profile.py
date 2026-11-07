"""Offline packet-size diagnosis only; no admission/worker under a raised cap."""
import json
from pathlib import Path
from unittest.mock import patch
from movie_factory import production_workflow as w,production_contracts as pc,production_knowledge as p
R=Path.cwd();C=w.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance';s=C.state(T);original=pc.compact_packet
# Read-only serialized packet reconstruction; the returned oversize form is
# explicitly not submitted and cannot authorize Bridge dispatch.
with patch.object(pc,'compact_packet',side_effect=lambda *a,**kw:original(*a,**dict(kw,maximum=1000000))):raw=C.packet(T)
g=raw.pop('governance397');raw.pop('packet_digest397');raw.pop('dependency_manifest397')
prospective=pc.compact_packet(raw,g,maximum=81920,source_transport402=True)
size=len(json.dumps({k:v for k,v in prospective.items() if k not in {'source_context','grounding_knowledge'}},sort_keys=True,ensure_ascii=False).encode())
x=dict(task=T,cycle=s['cycle'],current_cap_bytes=67584,measured_dynamic_bytes=size,proposed_cap_bytes=81920,prospective_roundtrip=pc.expand_packet402(prospective)['planning_inputs']==raw['planning_inputs'],scope='UNADMITTED offline size/roundtrip measurement only; no policy/task limit mutation, no native dispatch, no rule deletion.',remaining='Existing519ten-cycle grant only; no new spending, calls, model change or artistic acceptance.')
(R/'results/grip519-moving-connection/CONTEXT_PROFILE_MEASUREMENT.json').write_text(json.dumps(x,indent=2)+'\n');print(json.dumps(x))

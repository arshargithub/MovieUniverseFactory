"""One authorized serial fresh-context screen; no API fallback or production proof."""
from pathlib import Path
import json,tempfile
from movie_factory import production_workflow as wf,production_knowledge as pk,output_review485 as o
R=Path.cwd();D=R/'results/review485-boundary';c=wf.Controller(R,'.runtime/factory-entry.sqlite3');grant=json.loads((D/'call-authority.json').read_text())['grant'];prompt=json.loads((D/'screen-prompt.json').read_text());images=json.loads((D/'screen-images.json').read_text());cwd=Path(tempfile.mkdtemp(prefix='mf-review485-',dir='/private/tmp'))
r=o.run_frozen(c,grant,prompt,images,cwd,D/'screen-response.json','review485-screen01');print('Fresh screen returned',r['runtime']['model'],r['runtime']['reasoning_effort'],'usage_known',r['runtime'].get('usage') is not None)

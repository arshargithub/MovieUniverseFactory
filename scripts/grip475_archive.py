"""Archive exact handler registrations when reconstructable; never claim unmatched bytes."""
import json,hashlib
from pathlib import Path
R=Path.cwd();D=R/'results/grip475-enclosing';A=D/'source-archive';A.mkdir(exist_ok=True);records=[]
for cycle in range(420,424):
 b=json.loads((D/f'c{cycle}-brief.json').read_text())
 for path in ['src/movie_factory/adapters/blender/nihang_patch.py','src/movie_factory/failure_recovery438.py','src/movie_factory/production_contracts.py']:
  text=(R/path).read_text()
  if path.endswith('nihang_patch.py'):
   for first,last in [("        if kind == 'mounted_grip475_field':","        elif kind == 'mounted_thumb475':"),("        if edit['kind'] == 'mounted_grip475_field':","        elif edit['kind'] == 'mounted_thumb475':")]:
    i=text.index(first);j=text.index(last,i);text=text[:i]+text[j:].replace('        elif','        if',1)
   text=text.replace("'mounted_grip475_field',",'')
   if cycle<423:
    for first,last in [("        if kind == 'mounted_thumb475':","        elif kind == 'mounted_grip475':"),("        if edit['kind'] == 'mounted_thumb475':","        elif edit['kind'] == 'mounted_grip475':")]:
     i=text.index(first);j=text.index(last,i);text=text[:i]+text[j:].replace('        elif','        if',1)
    text=text.replace("'mounted_thumb475',",'')
  elif path.endswith('failure_recovery438.py'):
   for name in ['field']+(['thumb'] if cycle<423 else []):
    kind='mounted_grip475_field' if name=='field' else 'mounted_thumb475';file='nihang_grip475_field' if name=='field' else 'nihang_thumb475';text=text.replace("('"+kind+"','"+file+"'),",'').replace("'"+kind+"',",'');start=text.index("    if '"+kind+"' in kinds:");end=text.index('\n    if ',start+5);text=text[:start]+text[end+1:]
  else:
   start=text.index("    elif kinds == {'mounted_grip475_field'}:");end=text.index('\n    elif ',start+5);text=text[:start]+text[end+1:]
   if cycle<423:text=text.replace(",{'mounted_thumb475'}",'')
  sha=hashlib.sha256(text.encode()).hexdigest();matches=[v['sha256'] for v in b['source_bindings'].values() if v['path']==path];expected=matches[0] if matches else None;ok=sha==expected
  entry=dict(cycle=cycle,source=path,expected_sha256=expected,sha256=sha,verified=ok)
  if ok:
   p=A/f'c{cycle}-{Path(path).name}.snapshot';p.write_text(text);entry['archive']=str(p.relative_to(R))
  records.append(entry)
(D/'SOURCE_ARCHIVE.json').write_text(json.dumps(records,indent=2)+'\n');print('Exact shared-source matches',sum(x['verified'] for x in records),'/',len(records))

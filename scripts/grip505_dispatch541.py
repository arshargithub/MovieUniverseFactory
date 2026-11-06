from movie_factory.hash_validation479 import scope
with scope():
    """One exact admitted454native operation; no alternate launcher."""
    import json,sys
    from pathlib import Path
    from movie_factory import production_workflow as wf,production_knowledge as pk
    from movie_factory.native_admission import Bridge,BLENDER_BIN,timeout_limit
    R=Path.cwd();D=R/'results/grip505-surface/c541';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==541
    name=sys.argv[1];B=Bridge(C);step=next(x for x in s['planning_artifacts']['STRATEGIZING']['steps'] if x['id']==name);runs=B.runs(s)
    parent=step.get('native_parent') or (runs[step['depends_on'][0]]['artifacts'].get('native') or runs[step['depends_on'][0]]['parent'])
    run=B.dispatch(T,name,f'grip505-c541-{name}',parent=parent,blender_bin=BLENDER_BIN,timeout=timeout_limit(pk.read_json(R,step['native_recipe']['path']),task=T,unit='grip475'),recipe=step['native_recipe'])
    (D/(name+'-run.json')).write_text(json.dumps(run,indent=2)+'\n');print(run['status'],run.get('error'));print({k:v['path'] for k,v in run.get('artifacts',{}).items()});raise SystemExit(0 if run['status']=='RETURNED' else 1)

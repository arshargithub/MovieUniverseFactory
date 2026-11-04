"""Prepare source-verified render plan from456; keep455candidate unchanged."""
from pathlib import Path
R=Path.cwd();s=(R/'scripts/grip494_views456.py').read_text()
s=s.replace("D=R/'results/grip494-native/c456'","D=R/'results/grip494-native/c457'").replace("s['cycle']==455","s['cycle']==456")
s=s.replace('C455_REVIEW.json','C456_REVIEW.json').replace('results/grip494-native/c456/','results/grip494-native/c457/')
s=s.replace("cycle=455,technical='PASS'","cycle=456,technical='NOT_RUN'")
s=s.replace("eid='grip494-c455-result'","eid='grip494-c456-result'").replace("attempt='455:'","attempt='456:'")
s=s.replace("note='455actual", "note='456render admission was blocked by missing current-unit reviewed native source. No native render or pose edit ran. Retain455candidate:455actual")
s=s.replace("u.update(operations=['nihang_frames']","u.update(operations=['nihang_save','nihang_frames']")
s=s.replace("kt.update(id='grip494-c456')","kt.update(id='grip494-c457')")
s=s.replace("st.update(depends_on=[],native_parent=native,acceptance=b['early_proof'])","st.update(depends_on=['sourceSave'],acceptance=b['early_proof']);st.pop('native_parent',None)")
s=s.replace("requires=[],produces=['transport'],prerequisite_steps=[]","requires=['transport'],produces=['transport'],prerequisite_steps=['sourceSave']")
needle="b['output_review485']=dict("
insert="""save_recipe=dict(operation='nihang_save',frame=276,width=432,height=768,samples=4)
save_path='results/grip494-native/c457/sourceSave-recipe.json';write('sourceSave-recipe.json',save_recipe);save_bind=bind(save_path);b['source_bindings'][save_path]=save_bind
steps.insert(0,dict(id='sourceSave',kind='proof',depends_on=[],requirements=[q['id'] for q in b['requirements']],acceptance='No-edit reopen/save, scripts/dependencies and exact pose preserved; transport only.',native_recipe=save_bind,native_parent=native))
ops.insert(0,dict(id='sourceSave',recipe=save_bind,**{'class':'control'},requires=[],produces=['transport'],prerequisite_steps=[]))
"""
s=s.replace(needle,insert+needle)
s=s.replace("for x in steps})","for x in steps if x['id']!='sourceSave'})")
s=s.replace("first_operation='palmar'","first_operation='sourceSave'").replace("next_operation='palmar'","next_operation='sourceSave'")
s=s.replace('grip494-revise456','grip494-revise457').replace('grip494-scope456','grip494-scope457')
s=s.replace("for name in ['stage','dispatch','transport']:","""assignment=copy.deepcopy(pk.read_json(R,'results/grip494-native/EXCEPTION454.json')['assignment']);assignment.update(limit=7,recipes=[pk.digest(pk.read_json(R,o['recipe']['path'])) for o in ops],scope='Remainder of original490/494grant,457..463only. Retain455candidate, add no-edit native verification and static views; no pose variant or new spend.',reason='456render preflight requires current-unit reviewed native source; add standard no-edit save, preserving original grant ceiling.')
write('EXCEPTION457.json',dict(decision='approve_governance_exception',task=T,human_source=auth,assignment=assignment));C.governance(T,'exception',dict(authority=bind('results/grip494-native/c457/EXCEPTION457.json'),assignment=assignment),'grip494-exact457')
for name in ['stage','dispatch','transport']:""")
s=s.replace("f'scripts/grip494_{name}455.py'","f'scripts/grip494_{name}456.py'")
# Replace generated wrapper transformation block, not historical candidate paths.
start=s.index(" text=(R/f'scripts/grip494_")
end=s.index("print('456render-only",start)
s=s[:start]+""" text=(R/f'scripts/grip494_{name}456.py').read_text().replace('c456/','c457/').replace("s['cycle']==456","s['cycle']==457").replace('cycle=456','cycle=457').replace('grip494-c456-','grip494-c457-').replace('grip494-456-','grip494-457-').replace("'456; no native","'457; no native")
 text=text.replace('C455_REVIEW.json','C456_REVIEW.json')
 if name=='stage':
  text=text.replace('two used.478','three planning cycles used.478').replace('Eight original slots remain','Seven original slots remain')
  text=text.replace('456renders retained455candidate with485evidence scope.','457verifies saved455candidate then renders it with485scope.')
  text=text.replace('missing485render-evidence metadata blocked images.456reuses exact455native candidate','456requires current-unit source verification.457reopens exact455native candidate')
 (R/f'scripts/grip494_{name}457.py').write_text(text)
"""+s[end:].replace("'456render-only","'457source-verified render-only")
(R/'scripts/grip494_views457.py').write_text(s)
print('457script generated')

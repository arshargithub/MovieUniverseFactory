"""Generate455 wrappers from preserved454 scripts; no workflow/native execution."""
from pathlib import Path
r=Path.cwd()
for name in ['stage','dispatch','transport']:
 p=r/f'scripts/grip494_{name}.py';s=p.read_text()
 s=s.replace("results/grip494-native/brief.json","results/grip494-native/c455/brief.json").replace("results/grip494-native/steps.json","results/grip494-native/c455/steps.json")
 s=s.replace("R/'results/grip494-native'","R/'results/grip494-native/c455'").replace("R/'results/grip494-native'/","R/'results/grip494-native/c455'/")
 s=s.replace("s['cycle']==454","s['cycle']==455").replace('cycle=454','cycle=455').replace('grip494-c454-','grip494-c455-').replace('grip494-454-','grip494-455-').replace("'454; no native","'455; no native")
 if name=='stage':
  s=s.replace("strategy='results/grip494-native/STRATEGY.md'","strategy='results/grip494-native/c455/STRATEGY.md'")
  s=s.replace("failure='results/review492-astra-screen/REPORT.md'","failure='results/grip494-native/C454_REVIEW.json'")
  s=s.replace("cause='451was anatomically rejected after contact passed; Sol falsepassed it twice,492Astra rejects it. Isolate inherited435thumb basis before mesh compensation.'","cause='454native-rest thumb crossed shaft: shared28degree wrist cap could not reach measured67degree exterior branch. Separate thumb cap and seed native shortest-arc direction; no inherited axial roll.'")
  s=s.replace("previous_result='451contact success but visible fused thumb/index and wedge; review failed to catch before Director.'","previous_result='454actual17.5mmshaft penetration and visible through-pole thumb; rejected internally. No retained artistic improvement.'")
  s=s.replace("'director494','strategy494','controls'","'director494','strategy455','controls'")
 (r/f'scripts/grip494_{name}455.py').write_text(s)
print('455 wrappers prepared')

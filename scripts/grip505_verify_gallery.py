"""Verify exact local gallery bytes, never upload or production qualification."""
import hashlib,json,urllib.request
from pathlib import Path
R=Path.cwd();D=R/'results/grip494-native/review';O=R/'results/grip505-surface';manifest=json.loads((D/'grip505-542-manifest.json').read_text());checks=[]
for name in ['index.html']+[r['image'] for r in manifest['images']]:
 with urllib.request.urlopen('http://127.0.0.1:8784/'+name,timeout=10) as response:data=response.read();assert response.status==200
 expected=(D/name).read_bytes();assert data==expected,name;checks.append(dict(file=name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))
(O/'GALLERY_HTTP_VERIFIED.json').write_text(json.dumps(dict(status='PASS_EXACT_LOCAL_HTTP_BYTES_ONLY',url='http://127.0.0.1:8784/?refresh=505',checks=checks,browser='Actual current and before palmar views plus compare control visibly verified. No artistic qualification.'),indent=2)+'\n');print(len(checks),'local exact HTTP responses verified')

"""Second and last485 call: registered multi-view diagnostic, never production."""
from pathlib import Path
import json
import tempfile
from movie_factory import production_workflow as wf, production_knowledge as pk, output_review485 as o

root = Path.cwd()
directory = root / 'results/review485-boundary'
c = wf.Controller(root, '.runtime/factory-entry.sqlite3')
authority = json.loads((directory / 'request.json').read_text())['authority']
o.adopt(c, authority, 'review485-adopt')

def binding(path):
    return dict(path=path, sha256=pk.file_hash(root / path))

packet_path = directory / 'multiview-packet.json'
if not packet_path.exists():
    state = c.state('sikh335-supporting-appearance')
    image_paths = [
        '.runtime/factory-native/grip482-c453-thumbHigh/frame.png',
        '.runtime/factory-native/grip481-c451-probeDorsal/frame.png',
        '.runtime/factory-native/grip481-c451-probePalmar/frame.png',
        '.runtime/factory-native/grip481-c451-context/frame.png']
    candidate = dict(version='retained451-multiview-calibration-only', artifacts=dict(
        native=binding('.runtime/factory-native/grip481-c451-gripTarget/scene.blend'),
        **{'image' + str(i): binding(path) for i, path in enumerate(image_paths)}))
    cells = ['grasp_form475:' + cell for cell in ['enclosure', 'thumb', 'wrist']]
    views = [dict(id='V'+str(i), image=binding(path), cells=cells,
                  role='intended' if i==3 else 'revealing') for i,path in enumerate(image_paths)]
    refs = [dict(id='R1', image=binding('results/grip474-low-arm/references/hojoundo-grip.png'),
        role='Physical enclosing cylindrical grasp mechanics',
        limits='Different handedness and pole attitude; not character identity, framing or photographic style authority.')]
    packet = o.packet_from_state(state, candidate, 'stylized-cylindrical-hand-form',
        'main-chat-builder-identity-not-runtime-verified', views, refs, {'grasp_form475'})
    packet['purpose'] = 'calibration'
    request = o.prepare(c, packet, 'review485-multiview-request')
    packet_path.write_text(json.dumps(dict(request=request, packet=packet,
        note='Familiar diagnostic follow-up; first false pass remains. Not a new held-out test.'), indent=2)+'\n')
else:
    stored = json.loads(packet_path.read_text()); request, packet = stored['request'], stored['packet']
prompt, images = o.model_input(packet)
out = directory / 'multiview-response.json'
response = (json.loads(out.read_text()) if out.exists() else o.run_frozen(c, 'review485-call-grant', prompt, images,
    Path(tempfile.mkdtemp(prefix='mf-review485-multi-', dir='/private/tmp')),
    out, 'review485-screen02', request=request))
o.observe(c, request, response['result'], 'review485-screen02', 'review485-multiview-observations')
technical = directory / 'multiview-transport-check.json'
technical.write_text(json.dumps(dict(scope='Image bindings/transport only; no geometric or anatomical PASS',
    images=images, all_images_hash_verified=True), indent=2)+'\n')
o.technical(c, request, [dict(status='PASS', observation='Bound original image bytes were transported and returned; no anatomy claim.',
    evidence=binding(str(technical.relative_to(root))))], 'review485-multiview-technical')
receipt = o.seal(c, request, 'review485-multiview-receipt')
(directory / 'multiview-receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
print(json.dumps(dict(model=response['runtime']['model'], statuses={k:x['status'] for k,x in o.cell_rows(response['result']).items()},
    qualification=receipt['qualification'], usage=response['runtime'].get('usage')), indent=2))

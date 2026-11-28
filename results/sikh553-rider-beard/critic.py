"""Use the established isolated reviewer on C21. Keep engineering findings separate."""
from retained import *
from movie_factory import output_review485 as eyes
import tempfile
with scope():
    d=D/'retained-cheek'
    q=load(d/'independent-input.json')
    review=load(d/'builder-review.json')
    state=c.state(TASK)
    assert review['cycle']==state['cycle'] and review['native']==q['candidate']['artifacts']['native']
    target=d/'independent';target.mkdir(exist_ok=True)
    grant=target/'assignment.json'
    write_once(grant,dict(task=TASK,cycle=state['cycle'],director_request=bind('.runtime/requests/sikh-hero-facebuilder552.txt'),authority=bind(D/'director.txt'),native=review['native'],scope=q['domain'],calls=1,purpose='production',provider='Established independent tool-free Sol 6.1 High, ChatGPT authentication.'))
    prefix='sikh553-c21-beard-and-free-end'
    with closing(c.connect()) as con: events=eyes.events(con)
    if not any(e['id']==prefix for e in events):eyes.authorize_calls(c,bind(grant),1,'production',prefix)
    packet=eyes.packet_from_state(state,q['candidate'],q['domain'],'01a0878c-e7a2-75e0-873c-c31d97f879a1',q['views'],q['references'],set(q['criteria']))
    record=target/'request.json'
    if not record.exists():write_once(record,dict(request=eyes.prepare(c,packet,prefix+'-packet')))
    request=load(record)['request']
    prompt,images=eyes.model_input(packet)
    write_once(target/'input.json',dict(prompt=prompt,images=images))
    raw=target/'raw.json'
    if not raw.exists():eyes.run_frozen(c,prefix,prompt,images,Path(tempfile.mkdtemp(dir='/private/tmp',prefix='mf-rider-beard-')),ROOT/raw,prefix+'-call',request=request)
    result=load(raw)['result']
    eyes.observe(c,request,result,prefix+'-call',prefix+'-observation')
    with closing(c.connect()) as con: events=eyes.events(con)
    if not any(e['kind']=='technical' and e['data'].get('request')==request for e in events):
        eyes.technical(c,request,[dict(status='PASS',evidence=bind(d/'technical.json'),observation='All ten retained camera checks reopened the same C21 blend. Its facial rest geometry matches the C19 source. Rooted hair cleared the cloth in the sampled covering region. The panel shares eleven vertices with the turban.')],prefix+'-technical')
    dest=target/'receipt.json'
    if not dest.exists():write_once(dest,eyes.seal(c,request,prefix+'-seal'))
    print(load(dest)['visual_verdict'],flush=True)

"""Obtain the existing independent image review on the exact revised edit."""
import json
import tempfile
from contextlib import closing
from pathlib import Path

from movie_factory import output_review485 as eyes
from movie_factory import production_workflow as workflow
from movie_factory.hash_validation479 import scope
from assemble import D, bind, get, read, write

TASK = 'sikh-crowd-continuous'
ROOT = Path.cwd()
CONTROLLER = workflow.Controller(ROOT, '.runtime/factory-entry.sqlite3')


def main(supplement=False):
    folder = D/'support-review' if supplement else D
    state = CONTROLLER.state(TASK)
    assert state['cycle'] == 96
    q = read(folder/'independent-input.json')
    builder = read(folder/'BUILDER_REVIEW.json')
    assert builder['candidate'] == q['candidate'] and builder['request_independent_read']
    for binding in q['candidate']['artifacts'].values():
        get(binding)
    dst = folder/'independent'
    dst.mkdir(exist_ok=True)
    aid = 'quiet-edge-c96-support-views' if supplement else 'quiet-edge-c96-separate-critic'
    envelope = dict(task=TASK,cycle=96,source=bind('.runtime/requests/crowd-quiet-edge-after93.txt'),
            approval=bind(D.parent/'diagonal-blocking/additional-50.json'),candidate=q['candidate']['artifacts']['native'],
            builder_review=bind(folder/'BUILDER_REVIEW.json'),scope=q['domain'],calls=1,purpose='production',
            provider='Existing tool-free authenticated Sol 6.1 High reviewer. No API-key fallback.')
    assignment = dst/'assignment.json'
    if assignment.exists():
        assert read(assignment)==envelope
    else:
        write(assignment,envelope)
    with closing(CONTROLLER.connect()) as con:
        seen = eyes.events(con)
    if not any(e['kind']=='call_grant' and e['id']==aid for e in seen):
        eyes.authorize_calls(CONTROLLER,bind(assignment),1,'production',aid)
    packet = eyes.packet_from_state(state,q['candidate'],q['domain'],'01a0878c-e7a2-75e0-873c-c31d97f879a1',
            q['views'],q['references'],set(q['criteria']))
    request_file = dst/'request.json'
    if not request_file.exists():
        write(request_file,dict(request=eyes.prepare(CONTROLLER,packet,aid+'-packet')))
    req=read(request_file)['request']
    prompt,images=eyes.model_input(packet)
    write(dst/'input.json',dict(prompt=prompt,images=images))
    output=dst/'raw.json'
    if not output.exists():
        eyes.run_frozen(CONTROLLER,aid,prompt,images,Path(tempfile.mkdtemp(prefix='mf-verge-critic-',dir='/private/tmp')),
                        ROOT/output,aid+'-call',request=req)
    result=read(output)['result']
    print({k:v['status'] for k,v in eyes.cell_rows(result).items()},flush=True)
    eyes.observe(CONTROLLER,req,result,aid+'-call',aid+'-observations')


if __name__=='__main__':
    with scope():
        import sys
        main('--support' in sys.argv)

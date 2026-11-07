"""Prepared517tool-free calls; no native work, API-key fallback or promotion."""
import argparse,json,tempfile
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,output_review485 as o

ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'results/workflow517'


def bind(p):return dict(path=str(p.relative_to(ROOT)),sha256=pk.file_hash(p))


def freeze(p,value):
    if p.exists():assert json.loads(p.read_text())==value,'Frozen input changed: '+str(p)
    else:p.write_text(json.dumps(value,indent=2)+'\n')


def prepare():
    batches=json.loads((OUT/'planner-batches.json').read_text());calls=[]
    for n,b in enumerate(batches,1):
        calls.append(dict(id=f'workflow517-planner-{n:02d}',domain=b['id'],repeat_of=None,
            prompt=bind(OUT/f'planner-input-{n:02d}.json'),images=[],actor='planner',modality='text'))
    images=json.loads((OUT/'perception-manifest.json').read_text())['groups']
    for domain in ['support','assembly']:
        calls.append(dict(id='workflow517-image-'+domain,domain=domain,repeat_of=None,
            prompt=bind(OUT/(domain+'-prompt.json')),images=[x['image'] for x in images[domain]],actor='reviewer',modality='images'))
    oracle=json.loads((OUT/'perception-oracle.json').read_text())
    freeze(OUT/'campaign-oracle.json',oracle)
    data=dict(version=2,authority=bind(OUT/'DIRECTOR517.md'),maximum_calls=len(calls),purpose='calibration',
        model='gpt-6.1-sol',effort='high',calls=calls,oracle=bind(OUT/'campaign-oracle.json'))
    freeze(OUT/'campaign.json',data)
    freeze(OUT/'CALL_BUDGET.json',dict(status='FINITE_TECHNICAL_ALLOCATION_FOR_ADOPTED_TEST_SCOPE',
        maximum_reservations=len(calls),derivation=f'{len(batches)} text packets under24KBinput and24KBforecast-output bounds, plus2construction-grounded schematic image packets.',
        authority=data['authority'],source_interpretation='Director517explicitly authorizes implementation/testing of516items1–8. This finite technical allocation is agent-derived, not a claim that the Director dictated a number. It grants no new model/provider/spend or production scope.',
        model='Sol6.1 High',new_paid_api_spend=False,token_forecast='About120–180Kseparate-runtime tokens based on513and packet sizes; not a guarantee or root-chat total.',
        before_dispatch='Exact frozen inputs and same established tool-free ChatGPT-authenticated runtime under491standing media authority. Automatic approval review must allow the guarded launch; no alternate route if blocked.',
        stopping='No retries, prompt changes or majority votes; failed/unknown reservations count. Review capability remains unqualified regardless of matches. No call beyond this manifest.',
        excluded=['Native edits','Astra','new providers','paid API fallback','qualification or release authority']))
    return data


def main():
    p=argparse.ArgumentParser();p.add_argument('--run',action='store_true');p.add_argument('--one',action='store_true');args=p.parse_args();data=prepare()
    if not args.run:print(json.dumps(dict(prepared=True,maximum=len(data['calls']),calls=0)));return
    controller=wf.Controller(ROOT,'.runtime/factory-entry.sqlite3');grant='workflow517-diagnostic-grant'
    with controller.connect() as con:old=[e for e in o.events(con) if e['id']==grant]
    if not old:o.authorize_calls(controller,data['authority'],len(data['calls']),'calibration',grant,campaign=bind(OUT/'campaign.json'))
    summaries=[]
    for call in data['calls']:
        output=OUT/(call['id']+'-response.json')
        new=not output.exists()
        if output.exists():
            with controller.connect() as con:closed=[e for e in o.events(con) if e['kind']=='call_closed' and e['data']['call']==call['id']]
            assert len(closed)==1 and closed[0]['data']['status']=='RETURNED' and closed[0]['data']['response']==bind(output)
            response=json.loads(output.read_text())
        else:
            print('Dispatching '+call['id'],flush=True)
            response=o.run_frozen(controller,grant,json.loads((ROOT/call['prompt']['path']).read_text()),call['images'],
                Path(tempfile.mkdtemp(prefix='mf-workflow517-',dir='/private/tmp')),output,call['id'])
        item=dict(id=call['id'],actor=call['actor'],model=response['runtime']['model'],effort=response['runtime']['reasoning_effort'],
            response=bind(output),usage=response['runtime'].get('usage'),qualified=False)
        if call['modality']=='images':item['status_comparison']=o.calibration_score(ROOT,data,call['domain'],response['result'])
        else:
            rows=response['result'].get('cases',[])
            if isinstance(rows,dict):rows=[dict(v,id=k) for k,v in rows.items()]
            item['returned_case_ids']=[r.get('id') for r in rows]
            expected=json.loads((ROOT/call['prompt']['path']).read_text())['cases']
            item['case_coverage']=sorted(item['returned_case_ids'])==sorted(r['id'] for r in expected)
            item['semantic_coverage']='PENDING_SOURCE_BOUND_ADJUDICATION_NOT_INFERRED_FROM_IDS'
        summaries.append(item);freeze(OUT/(call['id']+'-transport.json'),item)
        print(json.dumps(dict(id=call['id'],returned=True,model=item['model'],usage=item['usage'])),flush=True)
        if item.get('case_coverage') is False:
            raise RuntimeError('PLANNER_CASE_COVERAGE_FAILED: no automatic retries or further calls')
        if args.one and new:
            (OUT/'campaign-progress.json').write_text(json.dumps(dict(calls=summaries,complete=len(summaries)==len(data['calls']),qualified=False),indent=2)+'\n')
            if len(summaries)<len(data['calls']):return
    freeze(OUT/'campaign-results.json',dict(calls=summaries,qualified=False,
        limits='Novel text anticipation and constructed geometry only; no movie-anatomy/video qualification or native successor.'))


if __name__=='__main__':main()

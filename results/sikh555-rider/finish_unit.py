"""Close the historical full-head measurement honestly after scoped clearance."""
from order import *
import argparse

def finish(slug,cycle):
    with scope():
        state=c.state(TASK)
        with closing(c.connect()) as con:
            _,plan,clears=ordered_units555.chain(ROOT,con,state)
        row=clears[-1]
        assert (row['cycle'],state['cycle'])==(cycle,cycle)
        g=c.retrospective_packet(TASK)['gates']['__requirements__']
        if g['status']!='TESTING':return
        folder=D5/f'{slug}-{cycle}-review'
        native=load(OUT/f'{slug}-c{cycle}-dress-run.json')['artifacts']['native']
        assert native==row['native']
        closed=row['unit']
        full=len(clears)==len(plan['units'])
        text=f'The builder and independent critic cleared the {closed} unit on this exact native file. '+('All registered units have now cleared.' if full else 'The complete dressed-head package is still open.')
        ident=f'sikh555-{slug}-c{cycle}-scoped-result'
        dest=folder/'unit-outcome.json'
        data=dict(dressed_identity=full,unit=closed,native=native,receipt=row['receipt'],observation=text)
        if not dest.exists():write(dest,data)
        assert load(dest)==data
        witness=bind(dest);before=bind(OUT/'first-dress-visible-rejection.json')
        evidence=dict(before=before,after=witness,review=row['report'],reference=bind(MASTER))
        c.retrospective(TASK,'outcome',dict(role='diagnostic',attempt=ident,evidence=evidence,observations=[dict(requirement='__requirements__',status='PASS' if full else 'NOT_TESTED',observation=text)]),ident+'-observe')
        c.retrospective(TASK,'evaluate',dict(key='__requirements__',evaluation=dict(admission_event=g['admitted_event'],outcome_event=ident+'-observe',result='effective' if full else 'inconclusive',observation=text,evidence=evidence,
            quality511=dict(actual=text,signal='dressed_identity',witness=witness),intervention517=dict(category='implementation',hypothesis='A separately reviewed native input can support the next wardrobe step.',prediction='All interdependent outcomes clear review in order.',counterfactual='A passing local feature cannot qualify the remaining costume.',signal='dressed_identity',before=dict(evidence=before,selector=['dressed_identity'],observed=False),after=dict(evidence=witness,selector=['dressed_identity'],observed=full)))),ident+'-evaluate')
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('slug');parser.add_argument('cycle',type=int)
    x=parser.parse_args();finish(x.slug,x.cycle)

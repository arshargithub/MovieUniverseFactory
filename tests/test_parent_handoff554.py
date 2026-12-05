import json
import pytest
from movie_factory import parent_handoff554 as gate, production_knowledge as pk

def test_rejected_child_and_partial_package_never_end_the_parent_grant(tmp_path):
    root=tmp_path
    p=root/'docs/knowledge/PARENT_GRANT_554.md';p.parent.mkdir(parents=True);p.write_text('policy')
    def store(name,data):
        f=root/name;f.write_text(json.dumps(data))
        return dict(path=name,sha256=pk.file_hash(f))
    source=store('grant','director');state=dict(task='rider',cycle=24,brief=dict(parent_package554=dict(outcomes=['groom','cloth'],authority=source)))
    progress={'remaining':126}
    def try_handoff(reason,rows):
        b=store('disposition',dict(task='rider',cycle=24,remaining=126,authority=source,outcomes=rows))
        gate.validate(root,state,reason,progress,dict(parent_disposition554=b))
    done=dict(action='integrated',evidence=source)
    for reason,rows,msg in [('director_review',{'groom':done},'INCOMPLETE_SCOPE'),('method_stop',dict(groom=dict(action='continue_internally'),cloth=done),'AUTHORIZED_WORK'),('director_review',dict(groom=done,cloth=dict(action='external_blocker',evidence=source)),'OPEN_OUTCOME')]:
        with pytest.raises(ValueError,match=msg):try_handoff(reason,rows)
    def stopped(options):
        try_handoff('method_stop', dict(groom=done, cloth=dict(action='material_choice', evidence=source, reason='Scope', alternatives_examined=options)))
    with pytest.raises(ValueError, match='UNASSESSED_ALTERNATIVE'):
        stopped(['change the garment construction'])
    with pytest.raises(ValueError, match='AUTHORIZED_WORK_REMAINS'):
        stopped([dict(method='Fit a separate shoulder seam', boundary='within_grant')])
    stopped([dict(method='Simplify the costume', boundary='material_direction', consequence='Removes the approved layered shoulder', evidence=source)])
    try_handoff('director_review',dict(groom=done,cloth=done))


def test_pre_final_continues_even_if_builder_offers_a_stop_reason():
    from unittest.mock import Mock
    controller = Mock()
    controller.state.return_value = {'stage':'EXECUTING', 'cycle':490, 'max_corrections':548}
    action = 'Inspect the face-covered ear in the existing views'
    result = gate.pre_final(controller, 'rider', reason='material_decision', next_action=action)
    assert (result['decision'], result['action']) == ('continue', action)
    assert gate.pre_final(controller, 'rider')['decision'] == 'continue'
    controller.handoff438.assert_not_called()


@pytest.mark.parametrize('reason,cycle,error', [
    ('authority_exhausted', 490, 'PARENT_CORRECTIONS_REMAIN'),
    ('director_review', 489, 'CURRENT_CYCLE'),
    ('explain_the_critic', 490, 'UNSUPPORTED_REASON'),
])
def test_pre_final_rejects_shortcuts(reason, cycle, error):
    from unittest.mock import Mock
    controller = Mock()
    controller.state.return_value = {'cycle':490, 'max_corrections':548}
    with pytest.raises(ValueError, match=error):
        gate.pre_final(controller, 'rider', reason=reason, cycle=cycle,
                       evidence={'report': 'bound elsewhere'}, event_id='stop')
    controller.handoff438.assert_not_called()


def test_replay_actual_c400_director_tradeoff_through_handoff(tmp_path, monkeypatch):
    """Replay the original package and decision in isolation from today's production ledger."""
    from pathlib import Path
    from shutil import copyfile
    from movie_factory.production_workflow import Controller
    repo = Path(__file__).resolve().parents[1]

    def copy(path):
        target = tmp_path / path
        target.parent.mkdir(parents=True, exist_ok=True)
        copyfile(repo / path, target)
        return {'path':path, 'sha256':pk.file_hash(target)}

    copy('docs/knowledge/PARENT_GRANT_554.md')
    folder = 'results/sikh578-rider/'
    record = copy(folder+'parent-disposition400.json')
    decision = copy(folder+'decision400.json')
    parent = pk.read_json(tmp_path, record['path'])
    for row in parent['outcomes'].values():
        copy(row['evidence']['path'])
        for alternative in row.get('alternatives_examined', []):
            copy(alternative['evidence']['path'])
    copy(parent['authority']['path'])
    history = pk.read_json(repo, folder+'material-window400.json')
    c = Controller(tmp_path, 'replay.sqlite3')
    state = dict(task=parent['task'], cycle=history['cycle'], stage='BRIEFING',
                 brief={'parent_package554':dict(authority=parent['authority'], outcomes=list(parent['outcomes']))})
    monkeypatch.setattr(c, 'state', lambda task: state)
    monkeypatch.setattr(c, 'governance_status', lambda task: dict(remaining=history['remaining'],
                                                               blocked_features=[],retirement=[]))
    verdict = gate.pre_final(c, parent['task'], reason='material_decision', cycle=400,
                             evidence=dict(decision=decision,parent_disposition554=record),
                             event_id='archived-c400')
    assert history['remaining'] == 50
    assert verdict['decision'] == 'ask_director'
    with c.connect() as con:
        assert con.execute('select count(*) from handoff_receipts438').fetchone()[0] == 1
    # Even that genuine historical tradeoff could not stop an independent executable branch.
    assert gate.pre_final(c, parent['task'], reason='material_decision',
                          next_action='Check a separate accepted shot')['decision'] == 'continue'


def test_pre_final_cannot_relabel_failed_review_as_delivery(tmp_path, monkeypatch):
    from movie_factory.production_workflow import Controller
    c = Controller(tmp_path, 'replay.sqlite3')
    state = dict(task='rider',cycle=490,max_corrections=548,stage='BRIEFING',brief={})
    monkeypatch.setattr(c, 'state', lambda task: state)
    monkeypatch.setattr(c, 'governance_status', lambda task: dict(remaining=58,retirement=[],blocked_features=[]))
    f=tmp_path/'failed.json'
    f.write_text(json.dumps({'status':'FAIL'}))
    evidence={'review':dict(path=f.name,sha256=pk.file_hash(f))}
    with pytest.raises(ValueError, match='NO_REVIEW_QUEUE'):
        gate.pre_final(c,'rider',reason='director_review',cycle=490,evidence=evidence,event_id='premature')


def test_pre_final_reports_actual_grant_end_without_claiming_readiness(tmp_path, monkeypatch):
    from movie_factory.production_workflow import Controller
    c = Controller(tmp_path, 'replay.sqlite3')
    state=dict(task='rider',cycle=548,max_corrections=548,stage='BRIEFING',brief={})
    monkeypatch.setattr(c,'state',lambda task: state)
    monkeypatch.setattr(c,'governance_status',lambda task: dict(remaining=0,retirement=[],blocked_features=[]))
    f=tmp_path/'progress.json'
    f.write_text(json.dumps({'status':'no retained progress'}))
    result=gate.pre_final(c,'rider',reason='authority_exhausted',cycle=548,
                          evidence={'progress':dict(path=f.name,sha256=pk.file_hash(f))},event_id='end')
    assert result['decision']=='report_grant_end'

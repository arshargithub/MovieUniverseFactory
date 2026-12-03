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

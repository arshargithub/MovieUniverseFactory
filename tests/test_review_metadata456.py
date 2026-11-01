import json
from pathlib import Path

import pytest

from movie_factory.production_knowledge import file_hash
from movie_factory.review_metadata456 import groups, validate_queue


def test_contiguous_and_cut_frame_mapping():
    rows = [dict(index=i, frame=f, source_id=s) for i,(f,s) in
            enumerate([(252,'a'),(253,'a'),(700,'b'),(701,'b'),(None,'gen')])]
    assert groups(rows) == [dict(first=0,last=1,offset=252,source_id='a'),
                            dict(first=2,last=3,offset=698,source_id='b'),
                            dict(first=4,last=4,offset=None,source_id='gen')]


@pytest.mark.parametrize('rows', [[],[dict(index=1,frame=252)],
                                 [dict(index=0,frame=252.5)],
                                 [dict(index=False,frame=252)]])
def test_bad_mapping_cannot_print_plausible_wrong_numbers(rows):
    with pytest.raises(ValueError): groups(rows)


def test_new_video_handoff_requires_actual_bound_export(tmp_path):
    def write(name, value):
        p=tmp_path/name
        p.write_text(json.dumps(value))
        return dict(path=name,sha256=file_hash(p))
    raw=write('raw.mp4', 'raw bytes')
    clip=write('review.mp4', 'review bytes')
    fm=write('map.json', dict(fps=24,frames=[dict(index=0,frame=252)]))
    q=dict(candidate=dict(clip=clip))
    with pytest.raises(ValueError, match='METADATA_REQUIRED'): validate_queue(tmp_path,q)
    data=dict(schema=1,source=raw,frame_map=fm,candidate=clip,frame_count=1,
              full_decode='PASS',visual_label_check='PENDING',
              printed=['clip_frame','source_frame','clip_time','fps','clip_id','revision'])
    q['review_metadata']=write('receipt.json',data)
    with pytest.raises(ValueError,match='UNVERIFIED'): validate_queue(tmp_path,q)
    data['visual_label_check']='PASS'
    q['review_metadata']=write('receipt.json',data)
    assert validate_queue(tmp_path,q) == [clip]
    q['candidate']['clip']=raw
    with pytest.raises(ValueError,match='METADATA_REQUIRED'): validate_queue(tmp_path,q)
    q['candidate']['clip']=clip
    (tmp_path/'map.json').write_text('{}')
    with pytest.raises(ValueError,match='STALE_BINDING'): validate_queue(tmp_path,q)


def test_static_only_queue_does_not_require_video_export(tmp_path):
    assert validate_queue(tmp_path,dict(candidate={'image':{'path':'view.png','sha256':'x'}})) == []


def test_supported_controller_blocks_unnumbered_video(tmp_path, monkeypatch):
    from movie_factory.production_workflow import Controller
    from movie_factory.native_admission import Bridge
    c=Controller(tmp_path,'.runtime/factory-entry.sqlite3')
    monkeypatch.setattr(c,'state',lambda task:dict(stage='EXECUTING',cycle=385))
    monkeypatch.setattr(c,'governance_status',lambda task:dict(remaining=0,blocked_features=[],retirement=[]))
    monkeypatch.setattr(Bridge,'runs',lambda self,state:{})
    clip=tmp_path/'raw.mp4';clip.write_bytes(b'synthetic test; no media/provider call')
    q=tmp_path/'queue.json';q.write_text(json.dumps(dict(status='AWAITING_DIRECTOR_AV',
         candidate={'clip':{'path':'raw.mp4','sha256':file_hash(clip)}})))
    binding=dict(path='queue.json',sha256=file_hash(q))
    with pytest.raises(ValueError,match='METADATA_REQUIRED'):
        c.handoff438('test','director_review',{'queue':binding},'test-handoff')
    with c.connect() as con:
        assert con.execute("SELECT count(*) FROM sqlite_master WHERE name='handoff_receipts438'").fetchone()[0] == 0

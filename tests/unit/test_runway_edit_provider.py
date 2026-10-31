import hashlib
import json
from pathlib import Path
from unittest.mock import patch

import httpx
import pytest

from movie_factory.providers.runway_edit_provider import RunwayEditProvider, RunwayImageTrialProvider
from movie_factory.providers.runway_provider import RunwayError


def setup_trial(tmp_path, response=200):
    video = tmp_path / 'source.mp4'
    video.write_bytes(b'\0\0\0\x18ftyp' + b'0'*600)
    image = tmp_path / 'frame.png'
    image.write_bytes(b'\x89PNG\r\n\x1a\n' + b'1'*600)
    def bind(p):
        return dict(path=p.name, sha256=hashlib.sha256(p.read_bytes()).hexdigest())
    calls = []
    def handler(request):
        calls.append(request)
        return httpx.Response(response, json={'id':'12345678-1234-4234-8234-123456789012'})
    client = httpx.Client(base_url='https://api.dev.runwayml.com', transport=httpx.MockTransport(handler))
    provider = RunwayEditProvider(tmp_path, tmp_path/'out', client=client)
    plan = dict(id='close-one', provider='runway_api', model='aleph2', prompt='Change only materials',
                video=bind(video), keyframe=bind(image), inputs=[bind(video),bind(image)], max_request_usd=1.12)
    meta = json.dumps(dict(format=dict(duration='4'), streams=[dict(codec_type='video',r_frame_rate='24/1',width=720,height=1280)])).encode()
    return provider, plan, calls, meta


def test_payload_and_at_most_once(tmp_path):
    p, plan, calls, meta = setup_trial(tmp_path)
    with patch('movie_factory.providers.runway_edit_provider.subprocess.check_output', return_value=meta):
        result = p.edit(plan)
        with pytest.raises(RunwayError, match='Already claimed'):
            p.edit(plan)
    assert result['cost_usd'] is None
    assert len(calls) == 1
    payload = json.loads(calls[0].content)
    assert payload['model'] == 'aleph2'
    assert payload['keyframes'][0]['at'] == 0
    assert 'outputFormat' not in payload  # documented default SDR MP4


def test_source_drift_and_underreservation_fail_before_network(tmp_path):
    p, plan, calls, meta = setup_trial(tmp_path)
    with patch('movie_factory.providers.runway_edit_provider.subprocess.check_output', return_value=meta):
        plan['max_request_usd'] = .5
        with pytest.raises(RunwayError, match='Reservation'):
            p.edit(plan)
    (tmp_path/'source.mp4').write_bytes(b'changed')
    with pytest.raises(Exception):
        p.edit(plan)
    assert not calls


def test_transport_failure_retains_claim_no_retry(tmp_path):
    p, plan, calls, meta = setup_trial(tmp_path, 503)
    with patch('movie_factory.providers.runway_edit_provider.subprocess.check_output', return_value=meta):
        with pytest.raises(RunwayError, match='503'):
            p.edit(plan)
        with pytest.raises(RunwayError, match='Already claimed'):
            p.edit(plan)
    assert len(calls) == 1
    assert json.loads((tmp_path/'out/close-one-1.json').read_text())['status'] == 'DISPATCH_UNCERTAIN'


def image_trial(tmp_path):
    old, plan, calls, _ = setup_trial(tmp_path)
    p = RunwayImageTrialProvider(tmp_path, tmp_path/'out', client=old.client)
    plan.update(id='image-one', model='gen4.5', duration=4,
                image=plan.pop('keyframe'), max_request_usd=.48)
    del plan['video']
    plan['inputs'] = [plan['image']]
    return p, plan, calls


def test_image_led_payload_contains_no_video_and_no_old_motion(tmp_path):
    p, plan, calls = image_trial(tmp_path)
    r = p.generate(plan)
    payload = json.loads(calls[0].content)
    assert payload['duration'] == 4 and payload['model'] == 'gen4.5'
    assert set(payload) == {'model', 'duration', 'ratio', 'promptText', 'promptImage'}
    assert r['cost_usd'] is None and r['estimated_credits'] == 48
    with pytest.raises(RunwayError, match='Already claimed'):
        p.generate(plan)
    assert len(calls) == 1


@pytest.mark.parametrize('change', ['video', 'duration', 'cost', 'correction'])
def test_image_trial_rejects_scope_drift_before_dispatch(tmp_path, change):
    p, plan, calls = image_trial(tmp_path)
    if change == 'video': plan['video'] = 'old-native.mp4'
    if change == 'duration': plan['duration'] = 8
    if change == 'cost': plan['max_request_usd'] = .2
    if change == 'correction': plan['id'] = 'image-two'
    with pytest.raises(RunwayError):
        p.generate(plan)
    assert calls == []


def test_third_image_requires_bound_extension_and_retains_rejection(tmp_path):
    p, plan, calls = image_trial(tmp_path)
    plan['id'] = 'image-three'
    with pytest.raises(RunwayError, match='extension'):
        p.generate(plan)
    source = tmp_path/'director.txt'; source.write_text('One more calibrated4second call')
    review = tmp_path/'rejection.json'; review.write_text(json.dumps({'director_verdict':'450VIDEO_REJECTED'}))
    def bind(f): return dict(path=f.name,sha256=hashlib.sha256(f.read_bytes()).hexdigest())
    ext = tmp_path/'extension.json'
    ext.write_text(json.dumps(dict(decision='approve_one_calibrated_image_retry',
        work_item='image-three',max_calls=1,max_request_usd=.48,
        source=bind(source),ledger_path='out/budget.jsonl')))
    plan.update(extension=bind(ext),correction_of=bind(review))
    result = p.generate(plan)
    assert result['estimated_credits']==48 and len(calls)==1
    with pytest.raises(RunwayError, match='Already claimed'):
        p.generate(plan)
    assert len(calls)==1

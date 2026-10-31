import hashlib
import json
from pathlib import Path
from unittest.mock import patch

import httpx
import pytest

from movie_factory.providers.runway_edit_provider import RunwayEditProvider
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

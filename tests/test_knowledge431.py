"""Finite retrieval regressions, not a visual-recognition benchmark."""
import json
from pathlib import Path
import pytest
from movie_factory import production_knowledge as pk
ROOT=Path(__file__).resolve().parents[1]

def packet(entity,op):
 return pk.task_packet(ROOT,dict(id='431-fixture',operation=op,entities=[entity],query='hand direction anatomical review',intent='synthetic retrieval fixture',phase='planning',inputs={pk.CATALOG:pk.file_hash(ROOT/pk.CATALOG)},open_decisions=[]))

@pytest.mark.parametrize('entity,op',[('sikh_hand','modeling'),('sikh_hand','contact'),('nihang_leader','motion'),('pashtun','modeling')])
def test_directional_false_pass_lesson_retrieved(entity,op):
 p=packet(entity,op);assert p['dispatch_ready'],p['blockers'];r=next(x for x in p['obligations'] if x['id']=='au_contact')
 assert '431' in r['action'] and 'FAIL/NOT_RUN' in r['action'] and 'visual431' in r['sources']

def test_music_not_loaded_with_hand_anatomy_rule():
 assert 'au_contact' not in {x['id'] for x in packet('music_reference','audio_analysis')['obligations']}

def test_prior_source_snapshots_unchanged():
 old=json.loads((ROOT/'results/nihang431-grip/source-pins.before.json').read_text());new=json.loads((ROOT/pk.PINS).read_text())
 #509/510reviewed append-only current authority amendments intentionally change
 # that source. Its pre-amendment snapshot remains exact; do not freeze current
 # authority at431or silently exempt all source freshness checks.
 before509=json.loads((ROOT/'results/review509-reference-audit/source-pins-before509.json').read_text())
 assert before509['sources']['current255']==old['sources']['current255']
 assert all(new['sources'][k]==v for k,v in old['sources'].items() if k not in {'governance397','current255'})
 current=new['sources']['current255']
 assert current['sha256']==pk.file_hash(ROOT/current['path'])
 assert new['sources']['governance397']['sha256']==pk.file_hash(ROOT/'docs/knowledge/GOVERNANCE_WORKFLOW_397.md')
 assert new['sources']['visual431']['sha256']==pk.file_hash(ROOT/'docs/knowledge/VISUAL_REVIEW_LIMITS_431.md')


def test_whole_sikh_packet_requires_scope_split_at_unchanged_budget():
 p=packet('sikh','motion')
 assert 'CONTEXT_TOO_LARGE_SPLIT_TASK_DO_NOT_TRUNCATE' in p['blockers']
 assert packet('sikh_hand','motion')['dispatch_ready']

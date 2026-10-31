from movie_factory import production_contracts as pc


def test_short_repeated_hashes_do_not_expand_text_table():
    short='a'*64;long='exact required instruction '*60
    original=dict(source_context={},values=[short,short,long,long,long,long])
    result=pc.compact_packet(original,{},maximum=4000,source_transport402=True)
    assert pc.expand_packet402(result)['values']==original['values']
    assert short not in {r['text'] for r in result.get('shared_text402',[])}
    assert long in {r['text'] for r in result.get('shared_text402',[])}


def test_binding_inventory_is_shared_but_judgment_and_metrics_stay_in_body():
    import json
    evidence={f'source{i}':{'path':f'results/evidence/{i}/'+'native-source.json','sha256':f'{i:064x}'} for i in range(60)}
    judgment={'observation':'Thumb is unqualified until actual review','threshold':1e-5,'decision':'UNKNOWN'}
    original={'source_context':{},'evidence':evidence,'judgment':judgment}
    p=pc.compact_packet(original,{},maximum=2500,source_transport402=True)
    assert p['judgment']==judgment
    assert p['evidence'].keys()=={'source_metadata402'}
    expanded=pc.expand_packet402(p)
    assert expanded['evidence']==evidence and expanded['judgment']==judgment


def test_short_repeated_structures_are_not_expanded_by_integrity_metadata():
    small={'values':['joint','frame'],'reason':'same condition'}
    long='actual required instruction '*70
    original={'source_context':{},'values':[small,small,long,long,long,long]}
    p=pc.compact_packet(original,{},maximum=4000,source_transport402=True)
    assert pc.expand_packet402(p)['values']==original['values']
    assert small not in [r['value'] for r in p.get('shared_values402',[])]

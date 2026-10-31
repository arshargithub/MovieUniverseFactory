from movie_factory import production_contracts as pc


def test_short_repeated_hashes_do_not_expand_text_table():
    short='a'*64;long='exact required instruction '*60
    original=dict(source_context={},values=[short,short,long,long,long,long])
    result=pc.compact_packet(original,{},maximum=4000,source_transport402=True)
    assert pc.expand_packet402(result)['values']==original['values']
    assert short not in {r['text'] for r in result.get('shared_text402',[])}
    assert long in {r['text'] for r in result.get('shared_text402',[])}

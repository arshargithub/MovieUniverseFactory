import copy,json,pytest
from movie_factory import retrospective as r,production_knowledge as p
from movie_factory.retro_trigger_codec502 import encode,decode

def test_exact_order_repeats_zero_backward_jumps_and_empty():
 for indices in [[],[0],[0,12,4,1,1700,0,1700],[3]*400]:assert decode(encode(indices),2000)==indices

def test_changed_count_range_payload_and_digest_fail_closed():
 for x in [dict(delta64='gA==',count=1),dict(delta64='AA==',count=2),dict(delta64='!!!!',count=1),dict(delta64='Ag==',count=1)]:
  with pytest.raises(ValueError):decode(x,1)
 source=dict(gates={'a':dict(status='OPEN',triggers=['z','a','bb'])},instruction='')
 x=r.encode_trigger_deltas502(r.encode_trigger_dictionary(source));assert r.expand_packet_gates(x)==source['gates']
 x['gates']['a']['status']='CLOSED'
 with pytest.raises(ValueError):r.expand_packet_gates(x)

def test_many_shared_long_event_ids_remain_lossless_and_bounded():
 source=dict(gates={str(i):dict(status='OPEN',reason='retain',triggers=[f'long-event-{j:05d}-source-bound-history' for j in range(i,2200)]) for i in range(6)},instruction='')
 old=r.encode_trigger_dictionary(source);new=r.encode_trigger_deltas502(old)
 assert r.expand_packet_gates(new)==source['gates']
 assert len(json.dumps(new))<len(json.dumps(old))


def test_delta_transport_composes_with_legacy402_and_rejects_tampered_payload():
 from movie_factory.production_contracts import expand_packet402
 source=dict(gates={'a':dict(status='OPEN',triggers=['z','a','bb'])},instruction='')
 encoded=r.encode_trigger_deltas502(r.encode_trigger_dictionary(source))
 packet=dict(source_context={},retrospective=encoded)
 actual=expand_packet402(packet)
 assert r.expand_packet_gates(actual['retrospective'])==source['gates']
 broken=copy.deepcopy(packet);broken['retrospective']['gates']['a']['triggers']['count']=99
 with pytest.raises(ValueError):expand_packet402(broken)


def test_prefix_table_roundtrip_unicode_tamper_and_402_composition():
 from movie_factory.retro_trigger_codec502 import encode_table,decode_table
 from movie_factory.production_contracts import expand_packet402
 table=['abc','abcdef','abxyz','grip502-511-failure','unicode-α']
 assert decode_table(encode_table(table))==table
 bad=encode_table(table);bad['prefix_table502'][1][0]=999
 with pytest.raises(ValueError):decode_table(bad)
 source=dict(gates={'g':dict(status='OPEN',triggers=table[::-1])},instruction='')
 encoded=r.encode_trigger_table502(r.encode_trigger_deltas502(r.encode_trigger_dictionary(source)))
 assert r.expand_packet_gates(encoded)==source['gates']
 assert r.expand_packet_gates(expand_packet402(dict(source_context={},retrospective=encoded))['retrospective'])==source['gates']
 broken=copy.deepcopy(encoded);broken['trigger_events386']['prefix_table502'][0][1]='changed'
 with pytest.raises(ValueError):r.expand_packet_gates(broken)

def test_long_opaque_id_dictionary_compresses_without_losing_any_gate():
 from movie_factory.retro_trigger_codec502 import encode_table,decode_table
 table=[f'current-task-{j:06d}-source-bound-failure-and-authority-α' for j in range(4000)]
 encoded=encode_table(table)
 assert isinstance(encoded['prefix_table502'],dict)
 assert decode_table(encoded)==table
 assert len(json.dumps(encoded))<12000
 source=dict(gates={str(i):dict(status='OPEN',triggers=table[i::3]) for i in range(8)},instruction='')
 packet=r.encode_trigger_table502(r.encode_trigger_deltas502(r.encode_trigger_dictionary(source)))
 assert r.expand_packet_gates(packet)==source['gates']
 for field,value in [('bytes',1),('codec','unknown'),('data','!!!!')]:
  bad=copy.deepcopy(encoded);bad['prefix_table502'][field]=value
  with pytest.raises(ValueError):decode_table(bad)
 bad=copy.deepcopy(encoded);bad['sha256']='0'*64
 with pytest.raises(ValueError):decode_table(bad)

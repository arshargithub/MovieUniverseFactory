"""Lossless signed-delta event-index transport. No policy or finding changes."""
import base64

def encode(indices):
 data=bytearray();previous=0
 for value in indices:
  if type(value) is not int or not 0<=value<2**31:raise ValueError('TRIGGER_CODEC_INDEX')
  delta=value-previous;previous=value;n=2*delta if delta>=0 else -2*delta-1
  while n>=128:data.append((n&127)|128);n>>=7
  data.append(n)
 return dict(delta64=base64.b64encode(data).decode('ascii'),count=len(indices))

def decode(value,table_length):
 if not isinstance(value,dict) or set(value)!={'delta64','count'} or type(value['count']) is not int or not 0<=value['count']<=100000:raise ValueError('TRIGGER_CODEC_FIELDS')
 raw=base64.b64decode(value['delta64'],validate=True)
 if len(raw)>5*value['count']:raise ValueError('TRIGGER_CODEC_SIZE')
 out=[];n=0;shift=0;previous=0
 for byte in raw:
  n|=(byte&127)<<shift
  if byte&128:
   shift+=7
   if shift>=35:raise ValueError('TRIGGER_CODEC_OVERFLOW')
  else:
   previous+=n//2 if n%2==0 else -(n//2)-1
   if not 0<=previous<table_length:raise ValueError('TRIGGER_CODEC_RANGE')
   out.append(previous);n=0;shift=0
 if shift or len(out)!=value['count']:raise ValueError('TRIGGER_CODEC_COUNT')
 return out


def encode_table(table):
 import hashlib,json
 if not isinstance(table,list) or len(table)>100000 or any(not isinstance(x,str) or len(x)>1024 for x in table):raise ValueError('TRIGGER_TABLE_SOURCE')
 previous='';rows=[]
 for text in table:
  i=0
  while i<min(len(previous),len(text)) and previous[i]==text[i]:i+=1
  rows.append([i,text[i:]]);previous=text
 raw=json.dumps(table,separators=(',',':')).encode()
 packed=json.dumps(rows,separators=(',',':'),ensure_ascii=False).encode()
 if 12000<len(packed)<=8*1024*1024:
  import zlib
  payload=base64.b64encode(zlib.compress(packed,9)).decode('ascii')
  if len(payload)+150<len(json.dumps(rows)):
   rows=dict(codec='zlib_json_v1',data=payload,bytes=len(packed))
 return dict(prefix_table502=rows,count=len(table),sha256=hashlib.sha256(raw).hexdigest())


def decode_table(value):
 import hashlib,json
 if not isinstance(value,dict) or set(value)!={'prefix_table502','count','sha256'} or type(value['count']) is not int or not 0<=value['count']<=100000:raise ValueError('TRIGGER_TABLE_FIELDS')
 rows=value['prefix_table502']
 if isinstance(rows,dict):
  import zlib
  if set(rows)!={'codec','data','bytes'} or rows['codec']!='zlib_json_v1' or type(rows['bytes']) is not int or not 0<=rows['bytes']<=8*1024*1024 or not isinstance(rows['data'],str) or len(rows['data'])>12*1024*1024:raise ValueError('TRIGGER_TABLE_PACKED_FIELDS')
  dec=zlib.decompressobj();raw=dec.decompress(base64.b64decode(rows['data'],validate=True),rows['bytes']+1)
  if len(raw)!=rows['bytes'] or not dec.eof or dec.unconsumed_tail or dec.unused_data:raise ValueError('TRIGGER_TABLE_PACKED_BYTES')
  rows=json.loads(raw)
 if not isinstance(rows,list) or len(rows)!=value['count']:raise ValueError('TRIGGER_TABLE_FIELDS')
 out=[];previous=''
 for row in rows:
  if not isinstance(row,list) or len(row)!=2 or type(row[0]) is not int or not 0<=row[0]<=len(previous) or not isinstance(row[1],str):raise ValueError('TRIGGER_TABLE_PREFIX')
  previous=previous[:row[0]]+row[1]
  if len(previous)>1024:raise ValueError('TRIGGER_TABLE_SIZE')
  out.append(previous)
 if len(set(out))!=len(out) or hashlib.sha256(json.dumps(out,separators=(',',':')).encode()).hexdigest()!=value['sha256']:raise ValueError('TRIGGER_TABLE_DIGEST')
 return out

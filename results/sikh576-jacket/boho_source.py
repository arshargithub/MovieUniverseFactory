"""Retrieve just the declared CC0 donor tunic from the official range-capable pack."""
import hashlib,io,json,urllib.request,zipfile
from pathlib import Path
url='https://files.makehumancommunity.org/asset_packs/shirts02/shirts02_ccby.zip'
class PublicPack(io.RawIOBase):
    def __init__(self):
        req=urllib.request.Request(url,method='HEAD')
        with urllib.request.urlopen(req,timeout=20) as r:self.size=int(r.headers['content-length'])
        self.pos=0
    def seek(self,pos,whence=0):
        self.pos=(self.size if whence==2 else self.pos if whence==1 else 0)+pos
        return self.pos
    def tell(self):return self.pos
    def read(self,n=-1):
        n=self.size-self.pos if n<0 else min(n,self.size-self.pos)
        if n<=0:return b''
        req=urllib.request.Request(url,headers={'Range':f'bytes={self.pos}-{self.pos+n-1}'})
        with urllib.request.urlopen(req,timeout=45) as r:
            if r.status!=206:raise RuntimeError('Expected a partial response')
            b=r.read(n)
        self.pos+=len(b)
        return b
out=Path('.runtime/art-direction/sikh576-jacket/boho-top');out.mkdir(exist_ok=True)
with zipfile.ZipFile(PublicPack()) as z:
    chosen=[e for e in z.infolist() if 'male_boho_top1/' in e.filename and Path(e.filename).suffix.lower() in ('.mhclo','.obj','.mhmat') and not e.is_dir() and Path(e.filename).suffix.lower() in ('.mhclo','.obj','.mhmat','.png','.txt','.mhskel','.json')]
    if not chosen:raise ValueError([n for n in z.namelist() if 'tunic' in n][:15])
    records=[]
    for e in chosen:
        path=out/Path(e.filename).name
        b=z.read(e)
        path.write_bytes(b)
        records.append(dict(file=str(path),size=len(b),sha256=hashlib.sha256(b).hexdigest()))
    Path('results/sikh576-jacket/boho-source.json').write_text(json.dumps(dict(author='Elvaerwyn',name='Male boho top 1',license='CC-BY (source attribution required)',rights='https://static.makehumancommunity.org/assets/assetpacks/shirts02.html',pack=url,files=records),indent=2)+'\n')

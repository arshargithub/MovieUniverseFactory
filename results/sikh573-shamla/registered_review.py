"""Supply the exact original photograph and registered role sheets on the same frozen native."""
from pathlib import Path
import sys
sys.path.insert(0,'results/sikh565-crown')
import produce as p
import review
d=Path('results/sikh573-shamla');n=int(sys.argv[1]);folder=d/f'c{n}-fit'
dest=d/f'c{n}-complete-references';dest.mkdir(exist_ok=True)
unit=p.load(d/'order.json')['units'][0];packet=p.load(folder/'independent-input.json')
pic,*docs=unit['references']
role='Original, unmirrored Director photograph. Compare the hanging black cloth on the seated man at image right. Our rider wears it on his other side.'
for ref in docs:
    assert p.bind(ref['path'])==ref
    role+='\n\n'+Path(ref['path']).read_text().strip()
packet['references'].append(dict(id='directors_original',image=pic,role=role,role_sources=docs,limits='The mirrored crop supplies the same-side comparison. The original and its notes govern this static released fit. The actual motorcycle costume and animation require separate proofs.'))
p.write(dest/'independent-input.json',packet);p.write(dest/'technical.json',p.load(folder/'technical.json'))
builder=p.load(folder/'builder-review.json')
# All observations were recorded on precisely this frozen geometry before either review.
review.D5=d
with p.scope():
    state=p.c.state(p.TASK)
    assert n==state['cycle']
    review.execute(dest,state,unit,'Compared static drape and preserved covered control at matched scale, plus both shoulders and rear.',checks=builder['checks'])

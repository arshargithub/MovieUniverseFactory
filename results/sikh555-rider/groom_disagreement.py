"""Independent read-only diagnostic of the conflicting beard assessments, at matched native scale."""
from order import *
from movie_factory import output_review485 as eyes
import tempfile,sys
sys.path.insert(0,str(Path('results/sikh553-rider-beard').resolve()))
from contact import board
from adjudicate import write_once

folder=D5/'groom-disagreement91';folder.mkdir(exist_ok=True)
def camera(slug,cycle,angle):
    run=load(OUT/f'{slug}-c{cycle}-{angle}-run.json')
    return Path(run['artifacts']['frame']['path'])
# Keep the earlier and later production observations out of the critic input.
# This diagnostic checks a disputed reference interpretation. It cannot clear a production unit.
sheet=folder/'matched-reveal.jpg'
if not sheet.exists():
    board(sheet,[(camera('lobuleoutline',76,'reveal'),'Native A'),(camera('cheekselvage',91,'reveal'),'Native B')],2,560,(100,199,684,694))
evidence=[bind(MASTER),bind(G/'actor-turnaround.png'),bind(D5/'lobuleoutline-76-review/profile.jpg'),bind(sheet)]
ask=dict(purpose='Investigate a disagreement about the facial groom. Independent read-only diagnostic, not a production verdict.',
    direction='The original painting and turnaround establish the rugged bearded rider. The later Director specifically requested fixing a beard that was busy and sticking out. The registered target is broad dark hair falling from the chin and jaw with restrained natural waves; the chin should read in profile, the beard should not balloon forward of the nose, and the moustache should grow from the lip into the cheeks.',
    inputs='First two images are the governing concept and turnaround, third is an actual native profile/front pair, fourth shows the exposed reveal in native A and B. Inspect scale and lighting before attributing a shape difference.',
    questions='Do both native versions meet that later direction and the underlying identity? Is there a visible regression between them or a common blocking defect? Distinguish a departure from painted surface treatment from a silhouette or anatomical defect. Give a specific visual observation including optional differences. If a real residual problem exists, say so.',
    format='Return JSON with verdict (blocking, uncertain, or consistent_with_direction), regression, observations, differences_from_painting and limitations.')
prefix='sikh555-groom-adjudication91'
with scope():
    auth=folder/'assignment.json'
    write_once(auth,dict(task=TASK,cycle=91,authority=bind(D5/'director.txt'),images=evidence,calls=1,purpose='calibration',diagnosis='Reconcile disputed groom criterion using the latest Director instruction; cannot promote art.'))
    with closing(c.connect()) as con:events=eyes.events(con)
    if not any(e['id']==prefix for e in events):eyes.authorize_calls(c,bind(auth),1,'calibration',prefix)
    write_once(folder/'input.json',dict(prompt=ask,images=evidence))
    result=folder/'response.json'
    if not result.exists():eyes.run_frozen(c,prefix,ask,evidence,Path(tempfile.mkdtemp(dir='/private/tmp',prefix='rider555-groom-')),ROOT/result,prefix+'-call')
    print(load(result)['result'])

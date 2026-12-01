"""Check the projected envelope at several heights; observations remain visual."""
from boards import *
import json
def measure(n,slug):
    folder=d/f'{slug}-{n}-review'
    # Outer contour landmarks read on the registered painting. Exclude top row,
    # where brushmarks break into separate highlights and lack a single edge.
    rows=np.array([112,130,155,185,220,252,278])
    paint=np.array([[325,503],[291,517],[244,535],[211,545],[183,552],[161,555],[155,556]])
    records={}
    for k,name in [(view(229,'left'),'C229'),(view(n,'left',slug),f'C{n}')]:
        rgb=np.asarray(k,dtype=float);dist=np.linalg.norm(rgb-rgb[:,10:11,:],axis=-1)
        extent=[]
        for y in rows:
            pixels=np.flatnonzero(dist[y]>22)
            extent.append([int(pixels[0]),int(pixels[-1])])
        lower_rows=[300,320,340,360,385,405,427,445,462,470]
        lower_art=[151,147,147,155,167,174,185,204,219,231]
        lower_native=[int(np.flatnonzero(dist[y]>22)[0]) for y in lower_rows]
        records[name]=dict(bounds=extent,mean_absolute_contour_error_px=float(np.abs(np.asarray(extent)-paint).mean()),
            lower_rear=dict(rows=lower_rows,reference=lower_art,native=lower_native,
            mean_absolute_error_px=float(np.abs(np.array(lower_art)-lower_native).mean())))
    result=dict(units='pixels in 768 square native camera',reference='Painted portrait registered at eye/nose/lip landmarks; manual readings approximate.',rows=rows.tolist(),target=paint.tolist(),candidates=records)
    (folder/'profile-measurement.json').write_text(json.dumps(result,indent=2)+'\n')
    return result

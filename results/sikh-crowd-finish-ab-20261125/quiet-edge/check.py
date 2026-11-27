"""Reconcile the actual native captures after image inspection."""
from math import dist
import numpy as np
from assemble import D, OLD, NATIVE, bind, get, read, renders, write


def data(folder):
    patch=read(get(read(folder/'step-run.json')['artifacts']['patch']))
    contacts={r['frame']:r for r in patch['foot_clearance']['frames']}
    rows={r['frame']:r for r in patch['performers']['0']}
    film=renders(folder,['load','plant'])
    section=list(range(357,377))
    span=lambda f:dist(*[v[:2] for v in contacts[f]['ankles']])
    eye=lambda f:film[f][1]['guard_facing']['0']
    centers=np.array([contacts[f]['hip_center'][:2] for f in section])
    direction=centers[-1]-centers[0]
    signed=np.diff(centers,axis=0)@(direction/np.linalg.norm(direction))
    near_ground_travel=[]
    for f in sorted(contacts)[1:]:
        for i in (0,1):
            z=max(contacts[n]['sole_height_over_road'][i] for n in (f-1,f))
            d=dist(contacts[f]['ankles'][i][:2],contacts[f-1]['ankles'][i][:2])
            if z<.005 and d>.025:
                near_ground_travel.append(dict(frame=f,foot=i,ground_move_m=d))
    metrics=dict(visible_frames=[357,376],
        opening_width_m=span(357),maximum_width_m=max(span(f) for f in section),
        initial_lead_placement_m=dist(contacts[357]['ankles'][1][:2],contacts[369]['ankles'][1][:2]),
        pelvis_yaw_range_degrees=float(np.ptp([eye(f)['root_yaw'] for f in section])),
        largest_reverse_hip_step_m=max(0.,-float(min(signed))),
        total_backtrack_m=-float(sum(min(x,0.) for x in signed)),
        hip_net_travel_m=dist(*centers[[0,-1]]),
        max_visible_gaze_error_deg=max(abs(eye(f)['degrees_to_rider']) for f in section),
        supported_gap_entire_move_m=max(min(r['sole_height_over_road']) for r in contacts.values()),
        max_first_lift_m=max(contacts[f]['sole_height_over_road'][1] for f in range(357,370)),
        minimum_sole_height_m=min(min(r['sole_height_over_road']) for r in contacts.values()),
        near_ground_travel=near_ground_travel,
        sole_overlaps=sum(r['overlapping_triangle_pairs'] for r in contacts.values()))
    return metrics,contacts,film


def main():
    old,prev,base=data(OLD); new,cur,film=data(NATIVE)
    for f in range(357,377):
        a,b=base[f][1],film[f][1]
        assert a['camera_matrix']==b['camera_matrix']
        for key in a['guard_facing']:
            if key!='0':
                assert a['guard_facing'][key]==b['guard_facing'][key], (f,key)
    marks = {k:{f:max(dist(a,b) for a,b in zip(prev[f]['ankles'],cur[f]['ankles']))
                if k=='ankles' else dist(prev[f][k],cur[f][k]) for f in (357,405)}
             for k in ('ankles','hip_center','shoulder_center')}
    assert max(v for d in marks.values() for v in d.values())<.001, marks
    write(D/'contact-and-cut-check.json',dict(previous=old,revised=new,endpoint_errors_m=marks,
            same_original_camera=list(range(357,377)),other_nine_unchanged_in_recorded_facing_and_position=True))
    for k in ('maximum_width_m','initial_lead_placement_m','pelvis_yaw_range_degrees','total_backtrack_m','supported_gap_entire_move_m','near_ground_travel','sole_overlaps','max_visible_gaze_error_deg'):
        print(k,old[k],new[k])

if __name__=='__main__':
    main()

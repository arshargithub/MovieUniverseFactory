"""Geometry-read gesture clocks only; never qualifies biological naturalness."""
import numpy as np

def clock(report):
 rows={x['frame']:np.asarray(x['body_relative_grip_anchor'],float) for x in report['rows']};low,high,end=[rows[f] for f in [301,330,376]];tol=.0005
 if min(np.linalg.norm(high-low),np.linalg.norm(high-end))<.05:raise ValueError('HOIST_CLOCK_NO_MEANINGFUL_RISE')
 moving=[f for f in range(302,331) if np.linalg.norm(rows[f]-low)>tol]
 high_frames=[f for f in range(302,353) if np.linalg.norm(rows[f]-high)<=tol]
 carry=[f for f in range(338,377) if np.linalg.norm(rows[f]-end)<=tol]
 if not moving or not high_frames or not carry:raise ValueError('HOIST_CLOCK_EVENTS_NOT_OBSERVED')
 onset=min(moving)-1;crest=min(high_frames);release=max(high_frames);settle=min(carry)
 if not onset<crest<=release<settle:raise ValueError('HOIST_CLOCK_EVENT_ORDER')
 events=dict(onset=onset,crest=crest,release=release,settle=settle)
 durations=dict(rise=(crest-onset)/24,crest=(release-crest)/24,recovery=(settle-release)/24)
 error={k:max(.4-v,0,v-.8) for k,v in durations.items()}
 return dict(events=events,durations_seconds=durations,interval_error_seconds=error,source_fps=24,reference_fps=30,measurement='Actual evaluated collar mesh centroid in moving shoulder-parent coordinates; not object origin or hand-bone translation.',event_tolerance_m=tol,clock_pass=all(x<=.05 for x in error.values()),artistic_acceptance=False)

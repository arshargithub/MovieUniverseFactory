from pathlib import Path
import json
import numpy as np

def inputs():
    d=Path('.runtime/factory-native/sikh552-rider-face-turban-c373-mounted578-dress')
    r=json.loads((d/'patch-evidence.json').read_text())
    c=json.loads((d/'contact-chart.json').read_text())
    return (np.array(r['native_render_paths']['released']),np.array(r['native_paths']['released']),
            np.array(r['native_paths']['covered']),(c['x'],c['z'],c['y']))

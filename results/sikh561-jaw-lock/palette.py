"""Run with the native installation's bundled OCIO Python binding."""
from pathlib import Path
import json
import PyOpenColorIO as ocio
cfg=ocio.Config.CreateFromFile('/Applications/Blender.app/Contents/Resources/5.2/datafiles/colormanagement/config.ocio')
transform=ocio.DisplayViewTransform(src=cfg.getColorSpace('scene_linear').getName(),display='sRGB',view='AgX')
proc=cfg.getProcessor(transform).getDefaultCPUProcessor()
source=json.loads(Path('.runtime/factory-native/sikh552-rider-face-turban-c184-jawowner561-dress/patch-evidence.json').read_text())['reference_beard']['owner561']
Path('results/sikh561-jaw-lock/display-palette.json').write_text(json.dumps({k:[round(x*255) for x in proc.applyRGB(v)] for k,v in source.items()},indent=2)+'\n')

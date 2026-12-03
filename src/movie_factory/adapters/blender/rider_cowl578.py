"""Dress the face and neck from registered film and wardrobe references."""
import importlib.util
from pathlib import Path
def build(out,root,parent,control,h):
    path=Path(__file__).with_name('rider_mounted_shamla578.py')
    spec=importlib.util.spec_from_file_location('retucked_mounted_cloth',path)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    return mod.build(out,root,parent,control,h,measured_tuck=True,folded_fall=True,neck_form=True)

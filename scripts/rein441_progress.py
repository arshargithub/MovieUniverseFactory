"""Present actual retained native renders; no new rendering or generated images."""
from pathlib import Path
from PIL import Image,ImageDraw
R=Path.cwd();D=R/'results/nihang441-rein'
items=[('Before: rejected backward curl',R/'.runtime/factory-native/leader429-c340-m3_source_right/frame.png'),('Current: inward curl; thumb NOT PASSED',R/'.runtime/factory-native/leader429-c366-right_contact441/frame.png'),('Revealing edge: thumb gap still too open',R/'.runtime/factory-native/leader429-c366-right_edge441/frame.png')]
im=Image.new('RGB',(1200,460),'#f2f0ea');dr=ImageDraw.Draw(im)
for i,(label,p) in enumerate(items):
 pic=Image.open(p).convert('RGB');pic.thumbnail((390,390));x=i*400+(400-pic.width)//2;im.paste(pic,(x,38));dr.text((i*400+9,13),label,fill='#17232b')
dr.text((12,438),'Actual frame333 controls. Finger direction improved; complete grasp rejected. No motion or production acceptance.',fill='#17232b');im.save(D/'progress366.jpg',quality=93)

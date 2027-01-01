cd $(dirname $0); NODE_PATH=${NODE_PATH:-$(npm root -g)} node r.js && python3 -c "
from PIL import Image
import glob
f=sorted(glob.glob('[1-8]_*.png'));b=Image.new('RGB',(2160,1920))
for i,x in enumerate(f):b.paste(Image.open(x).convert('RGB').resize((540,960),1),(i%4*540,i//4*960))
b.save('board.png')"

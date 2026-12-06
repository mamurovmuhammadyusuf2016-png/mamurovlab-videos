import sys
from rembg import remove, new_session
from PIL import Image
s=new_session('isnet-general-use')
for k in sys.argv[1:]:
    im=Image.open(f'frames/{k}.jpg').convert('RGB')
    remove(im,session=s).save(f'build/cut/{k}.png'); print(k)

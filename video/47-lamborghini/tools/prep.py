import numpy as np, cv2
from PIL import Image
def clean(k, keep=None):
    a=np.array(Image.open(f'build/cut/{k}.png')).astype(np.float32)
    al=a[...,3]; al=np.clip((al-110)/90,0,1)
    if keep is not None:
        H,W=al.shape; m=np.zeros_like(al); x0,y0,x1,y1=keep; m[int(y0*H):int(y1*H),int(x0*W):int(x1*W)]=1; al*=m
    # largest components only
    n,lab,st,_=cv2.connectedComponentsWithStats((al>.5).astype(np.uint8))
    big=[i for i in range(1,n) if st[i,4]>st[1:,4].max()*.08]
    al*=np.isin(lab,big).astype(np.float32); al=cv2.GaussianBlur(al,(3,3),0)
    a[...,3]=al*255; Image.fromarray(a.astype(np.uint8)).save(f'build/cut/{k}_fg.png')
    src=cv2.imread(f'frames/{k}.jpg'); mask=cv2.dilate((al>.05).astype(np.uint8)*255,np.ones((25,25),np.uint8))
    small=cv2.resize(src,None,fx=.5,fy=.5); ms=cv2.resize(mask,None,fx=.5,fy=.5)
    bg=cv2.inpaint(small,ms,9,cv2.INPAINT_TELEA); bg=cv2.resize(bg,(src.shape[1],src.shape[0]))
    out=src.copy(); mm=(cv2.GaussianBlur(mask,(31,31),0)/255.)[...,None]; out=(out*(1-mm)+bg*mm).astype(np.uint8)
    cv2.imwrite(f'build/cut/{k}_bg.jpg',out,[cv2.IMWRITE_JPEG_QUALITY,92]); print(k,'ok')
clean('K4'); clean('K5'); clean('K8'); clean('K2',keep=(0,.3,.62,1))
# assets sheet: chroma key
im=cv2.imread('frames/A_assets.jpg'); hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
g=((hsv[...,0]>35)&(hsv[...,0]<85)&(hsv[...,1]>120)&(hsv[...,2]>90)).astype(np.uint8)
fg=1-g; fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
n,lab,st,_=cv2.connectedComponentsWithStats(fg)
rgb=cv2.cvtColor(im,cv2.COLOR_BGR2RGB); idx=0; info=[]
for i in range(1,n):
    x,y,w,h,ar=st[i]
    if ar<400: continue
    m=(lab[y:y+h,x:x+w]==i).astype(np.uint8)
    m=cv2.erode(m,np.ones((3,3),np.uint8)); al=cv2.GaussianBlur(m.astype(np.float32),(3,3),0)
    crop=rgb[y:y+h,x:x+w].astype(np.float32)
    # despill green
    crop[...,1]=np.minimum(crop[...,1],np.maximum(crop[...,0],crop[...,2]))
    out=np.dstack([crop,al*255]).astype(np.uint8); Image.fromarray(out).save(f'build/cut/as{idx}.png'); info.append((idx,x,y,w,h)); idx+=1
print(info)

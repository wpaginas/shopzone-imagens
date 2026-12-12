import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage
src=cv2.imread('pk/futebol/01.jpg')
hsv=cv2.cvtColor(src,cv2.COLOR_BGR2HSV)
green=(hsv[...,0]>=45)&(hsv[...,0]<=90)&(hsv[...,1]>=90)&(hsv[...,2]>=60)
lab,n=ndimage.label(green); sizes=ndimage.sum(green,lab,range(1,n+1))
# full sign mask incl white elements: fill holes of big green comps
keep=np.zeros_like(green)
for j in np.argsort(sizes)[::-1][:3]: keep|=lab==j+1
sign=ndimage.binary_fill_holes(ndimage.binary_closing(keep,iterations=4))
# 1) erase football icon: fill circle region with sign green sampled
cx,cy,r=290,413,140
yy,xx=np.mgrid[:src.shape[0],:src.shape[1]]
circ=((xx-cx)**2+(yy-cy)**2<=r**2)&sign
gcol=np.median(src[green&(abs(xx-560)<60)&(abs(yy-560)<30)],axis=0)
out=src.copy().astype(np.float32)
good=(sign&~ndimage.binary_dilation(circ,iterations=2)&green).astype(np.float32)
num=cv2.GaussianBlur(src.astype(np.float32)*good[...,None],(0,0),40); den=cv2.GaussianBlur(good,(0,0),40)[...,None]
est=num/np.maximum(den,1e-3)
out=src.copy().astype(np.float32); out[circ]=est[circ]
# 2) Tabler ball-volleyball icon (MIT)
import cairosvg, io
svg=open('vb.svg').read().replace('stroke-width="2"','stroke-width="2.3"').replace('currentColor','#fff')
size=int(0.9*230*24/18)
png=cairosvg.svg2png(bytestring=svg.encode(),output_width=size*4,output_height=size*4)
icon=Image.open(io.BytesIO(png)).convert('RGBA').resize((size,size),Image.LANCZOS)
ic=Image.new('L',(src.shape[1],src.shape[0]),0); ic.paste(icon.split()[3],(cx-size//2,cy-size//2))
a=np.array(ic).astype(np.float32)/255
# shadow
sh=np.array(Image.fromarray((a*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(5))).astype(np.float32)/255
sh=np.roll(np.roll(sh,6,0),4,1)
out=out*(1-0.35*sh[...,None])
white=np.array([236,240,242],np.float32)
out=out*(1-a[...,None])+white*a[...,None]
out=np.clip(out,0,255).astype(np.uint8)
# 3) recolor sign green -> orange keeping luminance
hsv2=cv2.cvtColor(out,cv2.COLOR_BGR2HSV).astype(np.int32)
g2=(hsv2[...,0]>=40)&(hsv2[...,0]<=95)&(hsv2[...,1]>=60)
vmed=np.median(hsv2[...,2][g2])
hsv2[...,0][g2]=14
hsv2[...,1][g2]=225
hsv2[...,2][g2]=np.clip(hsv2[...,2][g2]/vmed*238,0,255)
out=cv2.cvtColor(hsv2.astype(np.uint8),cv2.COLOR_HSV2BGR)
cv2.imwrite('volei_var.jpg',out,[cv2.IMWRITE_JPEG_QUALITY,93])

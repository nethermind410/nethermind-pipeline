# Makes PREP_DIR (pre/) for cine.py: run where src/, fan/, up.onnx (Real-ESRGAN animevideov3) and midas.onnx (MiDaS v2.1 small) sit.
import sys,os,cv2,numpy as np,onnxruntime as ort
from PIL import Image
_=sys.argv;sys.argv=['x','src','.'];sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../swipes/build'));import shark_fridge as SF
net=ort.InferenceSession('up.onnx');mid=ort.InferenceSession('midas.onnx')
def up2(im):
    a=np.asarray(im,'f4').transpose(2,0,1)[None]/255
    y=net.run(None,{'x':a})[0][0].transpose(1,2,0).clip(0,1);return Image.fromarray((y*255).astype('u1')).resize((im.width*2,im.height*2),Image.LANCZOS)
def depth(im,out):
    a=cv2.resize(np.asarray(im,'f4')/255,(256,256),interpolation=cv2.INTER_AREA);a=(a-[.485,.456,.406])/[.229,.224,.225]
    d=mid.run(None,{mid.get_inputs()[0].name:a.transpose(2,0,1)[None].astype('f4')})[0].squeeze();d=(d-d.min())/(d.max()-d.min());cv2.imwrite(out,cv2.GaussianBlur((d*255).astype('u1'),(0,0),3))
os.makedirs('pre',exist_ok=True)
for i in sys.argv and [4472973,7143008,4205367,5576405,6346218,6263857,6126222]:
    im=Image.open(f'fan/{i}.png');im=up2(im) if im.width<1500 else im
    im.thumbnail((2400,4300),Image.LANCZOS);im.save(f'pre/{i}.png');depth(im,f'pre/{i}_d.png');print(i,im.size,flush=True)
for n,f in (('shark',SF.shark184),('fridge',SF.fridge185)): im=f();im.save(f'pre/{n}.png');depth(im,f'pre/{n}_d.png');print(n,im.size)

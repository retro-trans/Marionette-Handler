import numpy as np
from PIL import Image
from pathlib import Path
import sys,struct
def morton(n):
    x=np.arange(n)
    return sum(((x>>i)&1)<<(2*i) for i in range(10))
def decode(name):
    data=(Path('work/source')/(name+'.PVR')).read_bytes()
    offset=data.index(b'PVRT')+8
    fmt,layout,w,h=struct.unpack_from('<BBxxHH',data,offset)
    assert w==h and layout in range(1,5)
    a=morton(w)
    idx=a[:,None]+a[None,:]*2
    if layout<3:
        raw=np.frombuffer(data,'<u2')[-w*h:][idx]
    else:
        book=np.frombuffer(data,'<u2',1024,offset+8).reshape(256,4)
        codes=np.frombuffer(data,'u1')[-w*h//4:]
        raw=book[codes[idx//4],idx%4]
    if fmt==2:rgba=np.stack([(raw>>s&15)*17 for s in (8,4,0,12)],axis=2)
    elif fmt==0:rgba=np.stack([(raw>>s&31)*8 for s in (10,5,0)]+[(raw>>15)*255],axis=2)
    else:raise ValueError(fmt)
    return Image.fromarray(rgba.astype('uint8'))
if __name__=='__main__':
    for name in sys.argv[1:]:
        if name.startswith('-'):continue
        img=decode(name)
        print(name,img.size,img.getbbox())
        if '--write' in sys.argv:img.save('work/'+name+'.png')

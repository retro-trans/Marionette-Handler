"""Read Dreamcast texture headers and export a diagnostic atlas of unique textures."""
from pathlib import Path
from pvr import morton
import re,json,sys,hashlib,struct,numpy as np
from PIL import Image
def decode(data,i):
    n,fmt,k,w,h=struct.unpack_from('<IBBxxHH',data,i+4)
    assert fmt<=2 and k in [1,2,3,4,9,17]
    p=i+16
    if k==9:raw=np.frombuffer(data,'<u2',w*h,p).reshape(h,w)
    else:
        assert w==h
        a=morton(w)
        idx=a[:,None]+2*a[None,:]
        if k<3:
            if k==2:p+=min(n-8-2*w*h,2*((w*w-1)//3+3))
            raw=np.frombuffer(data,'<u2',w*h,p)[idx]
        else:
            length=64 if k==17 else 256
            book=np.frombuffer(data,'<u2',length*4,p).reshape(length,4)
            p+=length*8
            if k!=3:p+=1+(w*w//4-1)//3
            codes=np.frombuffer(data,'u1',w*h//4,p)
            raw=book[codes[idx//4],idx%4]
    if fmt==1:rgb=np.stack([(raw>>11)*8,((raw>>5)&63)*4,(raw&31)*8],axis=2)
    else:
        if fmt==0:alpha=(raw>>15)*255;rgb=np.stack([((raw>>v)&31)*8 for v in [10,5,0]],2)
        if fmt==2:alpha=(raw>>12)*17;rgb=np.stack([((raw>>v)&15)*17 for v in [8,4,0]],2)
        rgb=(rgb*alpha[:,:,None]+80*(255-alpha[:,:,None]))//255
    return rgb.astype('uint8')
def inventory():
    entries=[];unique={}
    for path in sorted(Path('work/source').rglob('*.PV?')):
        data=path.read_bytes()
        for i,m in enumerate(re.finditer(b'PVRT',data)):
            p=m.start()
            n,fmt,k,w,h=struct.unpack_from('<IBBxxHH',data,p+4)
            sha=hashlib.sha256(data[p:p+8+n]).hexdigest()
            idx=unique.setdefault(sha,len(unique))
            entries.append([path.relative_to('work/source').as_posix(),i,p,fmt,k,w,h,idx])
    return entries
if __name__=='__main__':
    rows=inventory()
    print(len(rows),len(set(x[-1] for x in rows)),rows[:2])
    if '--write' in sys.argv:
        Path('docs/textures.json').write_text(json.dumps(rows,indent=1))
        sheet=np.zeros((960,960,3),dtype='uint8')
        done=set()
        for name,i,p,fmt,k,w,h,idx in rows:
            if idx in done:continue
            rgb=decode((Path('work/source')/name).read_bytes(),p)
            a=rgb[np.arange(96)[:,None]*h//96,np.arange(96)[None,:]*w//96]
            y,x=divmod(idx%100,10)
            sheet[y*96:y*96+96,x*96:x*96+96]=a
            done.add(idx)
            if idx%100==99:
                Image.fromarray(sheet).save('work/sheet%d.png'%(idx//100))
                sheet.fill(0)
        if len(done)%100:Image.fromarray(sheet).save('work/sheet%d.png'%((len(done)-1)//100))

"""Compile English sprite-font runs into the existing PowerVR codebooks."""
from pvr import *
from PIL import ImageFont
import json
def labels():
    result={}
    def put(x,y,w,text,ink='white',h=16):
        result.setdefault(name,[]).append([x,y,w,h,text,ink])
    def stack(x,y,w,texts,ink='white',step=16,h=16):
        for n,t in enumerate(texts.split('|')):
            if t:put(x,y+n*step,w,t,ink,h)
    for name in ['SK_HOST_SELECT','SK_FILE_MAN']:
        put(88,24,112,'Memory card','black')
        put(88,40,96,'Controller','black')
        put(64,240,96,'Free blocks','black')
        put(168,88,32,'Yes')
        put(200,88,48,'No')
        if name=='SK_HOST_SELECT':put(168,120,32,'Yes')
        if name=='SK_FILE_MAN':put(168,136,48,'Load')
        if name=='SK_FILE_MAN':put(168,152,48,'Save')
        if name=='SK_FILE_MAN':put(168,168,32,'Exit')
    name='SK_HOST_SELECT'
    put(160,240,96,'Back to title','black')
    put(0,160,84,'Back to title')
    put(0,176,16,'')
    name='SK_TO01'
    for y,color in [(96,'black'),(144,'white')]:
        put(192,y,64,'Random',color)
        put(192,y+16,64,'Next fight',color)
        put(192,y+32,32,'Stop',color)
    put(224,192,32,'Yes')
    put(208,208,48,'No')
    name='SK_TO02'
    for y,w,s in [(0,32,'Add'),(16,64,'Remove'),(32,64,'Swap'),(48,64,'Start'),(64,32,'Exit')]:put(192,y,w,s,'black')
    name='CONFIG1'
    stack(0,314,120,'Sound|Cursor speed|Controls','black',40,20)
    name='CONFIG2'
    put(144,462,40,'Exit','black',22)
    name='MARCS01'
    stack(0,256,72,'Unit|Program|Weapons|Parts|Service|Shop|Trial|Exit')
    stack(80,272,48,'Memory')
    stack(80,288,128,'Accelerator|Main motor')
    stack(80,320,96,'Damper|Radar')
    stack(80,352,128,'Energy pack|Armor plate')
    # Weapons and the separate Details button share one row of the atlas.
    put(256,128,112,'Main weapon')
    put(368,128,80,'Details',h=18)
    stack(256,144,96,'Sub weapon')
    stack(256,160,128,'Special weapon')
    stack(256,256,72,'Paste|Edit mode|Select|Trace on|Trace off|Help on|Help off|Auto fix|Test run|Memory')
    put(328,256,72,'Undo')
    stack(416,0,80,'Close arc|Mid arc|Long arc|Debug')
    for row,titles in enumerate([['Move','Boost','Fire'],['Scan','If','Label']]):
        for col,text in enumerate(titles):put(256+col*32,176+16*row,48 if text in ('Label','Del') else 32,text)
    put(256,208,48,'Copy')
    put(304,208,32,'Del')
    put(64,400,32,'Back')
    put(0,400,64,'Weapons')
    put(0,384,88,'Unit info 1')
    put(144,480,84,'Unit info 2')
    put(0,416,128,'Part details')
    put(0,432,128,'System details')
    put(176,256,48,'OK',h=24)
    put(160,320,48,'Timer')
    put(160,336,80,'Color')
    put(256,112,48,'Repair')
    put(316,112,56,'Clean')
    put(376,112,48,'Oil')
    put(424,112,56,'Rebuild')
    for j,t in enumerate('YMDHM'):put(j*16,240,16,t)
    put(256,432,32,'Bal.')
    stack(160,2,64,'CPU speed|Durability|Radar|Weight|Mobility','teal',24,12)
    stack(272,2,96,'Main weapon|Sub weapon','teal',24,12)
    put(272,50,128,'Special weapon','teal',12)
    put(112,122,88,'Energy use','teal',12)
    stack(16,146,112,'Armor plate|Accelerator|Energy pack|Main motor','teal',24,12)
    stack(160,170,56,'Radar|Damper|Memory','teal',24,12)

    name='3D_GAGE2'
    put(134,204,60,'Resume','pause',22)
    put(48,230,146,'        :  Exit','pause',22)
    name='CHIP'
    put(4,294,32,'Start','chip',14)
    put(4,332,32,'Start','chip',14)

    name='RESULT'
    # White-on-transparent lettering used twice in the failure overlay.
    put(0,204,88,'RESULT','white',14)
    name='TRIAL02'
    stack(0,384,80,'Class S|Class A|Class B|Class C','black',32,28)
    stack(80,384,80,'Class E|Class D','black',32,28)
    for j in range(8):put(160+80*(j//4),384+32*(j%4),72,'Test '+str(j+1),'black',28)
    name='SHOP01'
    put(290,2,32,'Buy','dark',16)
    put(290,22,32,'Sell','dark',16)
    put(290,42,32,'Sum','dark',16)
    for j in [2,22]:
        put(354,j,18,'x','dark')
        put(488,j,18,'Y','dark')
    put(428,42,18,'Y','dark')
    put(290,66,108,'Basic Set','dark',14)
    put(354,80,112,'Maintenance','dark')
    put(290,96,58,'Memory','dark')
    put(354,96,108,'Main weapon','dark')
    put(290,112,106,'Accelerator','dark')
    put(290,128,106,'Main motor','dark')
    put(290,144,58,'Damper','dark')
    put(354,144,84,'Sub weapon','dark')
    put(290,160,58,'Radar','dark')
    put(354,160,122,'Special weapon','dark')
    put(290,176,108,'Energy pack','dark')
    put(290,192,108,'Armor plate','dark')
    for x,y in [(290,210),(402,210),(402,322)]:
        stack(x,y,96,'Tournaments|Buy|Sell|Checkout','dark',28,18)
    put(68,364,66,'Total','dark',18)
    put(68,388,112,'Check out?','dark',18)
    put(226,364,18,'Y','dark',18)
    put(0,496,32,'Yes','dark')
    put(32,496,48,'No','dark')

    name='SK_FILE_MAN'
    put(200,24,32,'Unit','black')
    put(184,40,48,'Load','black')
    put(184,56,48,'Save','black')
    put(200,72,32,'Exit','black')
    put(168,120,32,'Unit')
    put(160,240,32,'All')
    put(192,240,32,'All','black')
    put(168,72,32,'DC','black')
    put(64,96,16,'R')
    for j,t in enumerate('ENU'):put(216,120+j*16,16,t)
    put(224,240,32,'M.')
    put(64,224,16,'R','black')
    for j,t in enumerate('ENUM.'):put(240,j*16,16,t,'black')
    name='CONFIG1'
    put(0,336,80,'Stereo','white',20)
    put(80,336,80,'Mono','white',20)
    for j,t in enumerate(['Slow','Normal','Fast']):put(40*j,376,40,t,'white',20)
    put(0,456,40,'OK','white',20)
    put(0,476,100,'Cancel','white',20)

    name='SK_HOST_SELECT'
    for x,y,w,t in [(200,24,32,'Unit'),(200,40,48,'Load'),(200,56,48,'Save'),(168,72,32,'DC'),(200,72,32,'Exit')]:
        put(x,y,w,t,'black')
    put(168,136,48,'Load')
    put(168,152,48,'Save')
    put(168,168,32,'Exit')
    name='SK_TO02'
    for y,w,s in [(0,32,'Add'),(16,64,'Remove'),(32,64,'Swap'),(48,64,'Start'),(64,32,'Exit')]:put(128,y,w,s)
    result['SK_TO01B']=result['SK_TO01'].copy()
    for name in ['LOGIN','SK_LOGIN']:
        put(128,336,116,'Handle')
        put(128,356,64,'Birthday')
        put(128,380,64,'Login')
    for name in ['OPENING','SK_OPENING']:
        put(120,210,84,'Starting...','boot',20)

    return result
def glyphs(label,w,h):
    if not label:return np.zeros((h,w),bool)
    for size in range(h+1,7,-1):
        font=ImageFont.truetype('C:/Windows/Fonts/ARIALNB.TTF',size)
        mask=font.getmask(label,mode='1')
        a,b=mask.size
        if a<=w-2 and b<=h-2:break
    assert a<=w and b<=h,label
    bits=np.zeros((h,w),bool)
    bits[(h-b)//2:(h-b)//2+b,1:a+1]=np.array(mask).reshape(b,a)>0
    return bits
def compile_labels(name,items):
    data=bytearray((Path('work/source')/(name+'.PVR')).read_bytes())
    fmt,layout,w,h=struct.unpack_from('<BBxxHH',data,24)
    assert fmt in (0,2) and layout in (1,2,3,4) and w==h
    a=morton(w)
    idx=a[:,None]+2*a[None,:]
    if layout<3:raw=np.frombuffer(data,'<u2',w*h,32 if layout==1 else len(data)-2*w*h)
    else:
        book=np.frombuffer(data,'<u2',1024,32).reshape(256,4)
        codes=np.frombuffer(data,'u1',w*h//4,2080+(1+(w*h//4-1)//3 if layout==4 else 0))
        alpha=(book>>12).astype(float)
        rgb=np.stack([((book>>shift)&15).astype(float) for shift in (8,4,0)],axis=-1)
        light=rgb.mean(2)
    for x,y,ww,hh,label,color in items:
        bits=glyphs(label,ww,hh)
        q=idx[y:y+hh,x:x+ww]
        if layout<3:
            raw[q]=np.where(bits,0xffff if color=='white' else 0xf000,0x0f99)
        else:
            assert not (x|y|ww|hh)&1
            patterns=bits.reshape(hh//2,2,ww//2,2).transpose(0,2,3,1).reshape(-1,4) @ [1,2,4,8]
            target=(np.arange(16)[:,None]>>np.arange(4)&1)*15
            error=(alpha[None,:,:]-target[:,None,:])**2+((light-(15 if color=='white' else 0))*alpha/15)**2
            if color=='boot':
                rgb=np.stack([((book>>shift)&31).astype(float) for shift in (10,5,0)],axis=-1)
                wanted=target[:,:,None]*2
                error=(((book>>15).astype(float)-1)*32)**2+((rgb[None,:,:,:]-wanted[:,None,:,:])**2).mean(3)
            if color=='teal':
                wanted=np.where(target[:,:,None]>0,15,[1,9,7])
                error=(alpha[None,:,:]-15)**2+((rgb[None,:,:,:]-wanted[:,None,:,:])**2).mean(3)
            if color=='white':
                error=(alpha[None,:,:]-target[:,None,:])**2+(((rgb-15)*alpha[:,:,None]/15)**2).mean(2)[None,:,:]
            if color in ('dark','chip','pause'):
                old=codes[q[::2,::2]//4]
                bg=np.percentile(rgb[old],70,axis=(0,1,2))
                if color=='chip':bg=np.full(3,15)
                wanted=(15-target[:,:,None])*bg/15
                opacity=15
                if color=='pause':
                    wanted=np.where(target[:,:,None]>0,15,[3,2,4])
                    opacity=np.where(target[:,None,:]>0,15,9)
                error=(alpha[None,:,:]-opacity)**2+((rgb[None,:,:,:]-wanted[:,None,:,:])**2).mean(3)
            codes[q[::2,::2]//4]=error.sum(2).argmin(1)[patterns].reshape(hh//2,ww//2)
    if layout in (2,4):
        assert fmt==2
        affected=np.zeros((w,w),bool)
        for x,y,ww,hh,*_ in items:affected[y:y+hh,x:x+ww]=True
        offset=len(data)-2*w*w if layout==2 else 2080+1+(w*w//4-1)//3
        pixels=raw[idx] if layout==2 else book[codes[idx//4],idx%4]
        def channels(p):
            a=(p>>12).astype(float)
            return np.stack([a]+[a*(p>>s&15)/15 for s in (8,4,0)],axis=-1)
        rgba=channels(pixels)
        while w>(1 if layout==2 else 2):
            w//=2
            rgba=rgba.reshape(w,2,w,2,4).mean((1,3))
            affected=affected.reshape(w,2,w,2).any((1,3))
            ix=idx[:w,:w]
            if layout==2:
                offset-=2*w*w
                dst=np.frombuffer(data,'<u2',w*w,offset)
                v=rgba[affected].copy()
                v[:,1:]*=15/np.maximum(v[:,:1],0.001)
                dst[ix[affected]]=v.round().astype(int) @ [4096,256,16,1]
            else:
                offset-=w*w//4
                dst=np.frombuffer(data,'u1',w*w//4,offset)
                tiles=np.unique(ix[affected]//4)
                flat=np.empty((w*w,4))
                flat[ix]=rgba
                vectors=channels(book).reshape(256,16)
                for batch in np.array_split(tiles,1+len(tiles)//128):
                    delta=flat.reshape(-1,16)[batch,None,:]-vectors
                    dst[batch]=(delta**2).sum(2).argmin(1)
        assert offset in (34,2081),offset
    return data
if __name__=='__main__':
    mapping=labels()
    for name,items in mapping.items():print(name,len(items),items[0],len(compile_labels(name,items)))
    if '--write' in sys.argv:Path('work/ui/labels.json').write_text(json.dumps(mapping,indent=1))

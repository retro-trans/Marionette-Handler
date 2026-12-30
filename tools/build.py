from inspect_ui import *
from vwf import render,measure
from shutil import copyfile
from struct import pack
out=Path('work/output')
table=[]
fwd={}
back={}
for i in range(256):
    j=i
    for _ in range(8):j=(j>>1)^(0xd8018001 if j&1 else 0)
    table.append(j)
    fwd[i]=i*2^(285 if i>=128 else 0)
    back[i^fwd[i]]=i
def sector(s):
    s=bytearray(s)
    crc=0
    for b in s[:2064]:crc=(crc>>8)^table[(b^crc)&255]
    s[2064:2068]=pack('<I',crc)
    for start,n,m,step,inc in [(2076,86,24,2,86),(2248,52,43,86,88)]:
        for k in range(n):
            i=k//2*step+(k&1)
            a=b=0
            for _ in range(m):
                v=s[12+i]
                a=fwd[a^v]
                b^=v
                i=(i+inc)%(m*n)
            a=back[fwd[a]^b]
            s[start+k]=a
            s[start+n+k]=a^b
    return s
from program import refs,ids
def repack(buf,edits):
    pos=0x53b74
    locations={}
    for i in ids:
        s=edits[f'{i:x}'].upper().encode()+b'\0'
        if pos<=0x54a10<pos+len(s):pos=0x54a14
        assert pos+len(s)<=0x54da4
        locations[i]=pos
        buf[pos:pos+len(s)]=s
        pos=(pos+len(s)+3)&~3
    for n,i in enumerate(refs):
        if i in locations:
            ptr=0x640fc+n*4
            buf[ptr:ptr+4]=pack('<I',0x8c010000+locations[i])
    return locations

def patch_movie():
    from movie import compile_movie,packets,data
    lba,size=next((l,n) for p,l,n in walk() if p=='TEST.SFD')
    assert lba==516147 and size==len(data)
    english=compile_movie()
    changed=[i for i in packets if data[i:i+2018]!=english[i:i+2018]]
    print('Opening packets:',len(changed),flush=True)
    return english,changed

def build(edits):
    assert hashlib.sha256(d).hexdigest()=='68802420f68881ab61c58ee0ed2847aab61cd24518d2dc7a34cddd314ad6e002'
    buf=bytearray(d)
    loc=repack(buf,edits)
    for off,en in edits.items():
        i=int(off,16)
        end=d.index(0,i)
        jp=d[i:end].decode('cp932')
        tokens=lambda s:re.findall(r'[a-z]\d{3}|\n',s)
        assert tokens(jp)==tokens(en),(off,jp,en)
        en=edits[off]=render(i,en,jp)
        if i in loc:continue
        cap=end-i
        if i in (0x584c0,0x584c8):cap=7
        if i in range(0x66014,0x66824,516) or i in range(0x66828,0x76620,516):cap=511
        if 0x7ba28<=i<=0x7c298:cap=89
        if 0x7e7a0<=i<=0x7eb20:cap=63
        if 0x801a8<=i<=0x804c8:cap=159
        assert len(en.encode('cp932'))<=cap and not any(d[end:i+cap+1]),(off,en,len(en),cap)
        buf[i:i+cap]=en.encode('cp932').ljust(cap,b'\0')
    base=(548416-last)*2352
    changes={}
    with tracks[-1].open('rb') as src:
        src.seek(base)
        for i in range(0,len(d),2048):
            s=src.read(2352)
            a=buf[i:i+2048]
            assert s[16:16+len(a)]==d[i:i+2048] and sector(s)==s
            if a!=d[i:i+2048]:changes[src.tell()-2352]=sector(s[:16]+a+s[16+len(a):])
    from labels import compile_labels
    files={p:(l,n) for p,l,n in json.loads(Path('docs/files.json').read_text())}
    textures={}
    for name,items in json.loads(Path('work/ui/labels.json').read_text()).items():
        l,n=files[name+'.PVR']
        assert l>=last+225
        original=read(l,n)
        assert original==Path('work/source',name+'.PVR').read_bytes()
        asset=compile_labels(name,items)
        assert len(asset)==n
        start=(l-last)*2352
        textures[start]=asset
        with tracks[-1].open('rb') as src:
            src.seek(start)
            for j in range(0,n,2048):
                s=src.read(2352)
                chunk=asset[j:j+2048]
                if chunk!=original[j:j+2048]:
                    assert sector(s)==s
                    changes[src.tell()-2352]=sector(s[:16]+chunk+s[16+len(chunk):])

    from movie import data as original_movie
    english,changed=patch_movie()
    start=(516147-last)*2352
    textures[start]=english
    with tracks[-1].open('rb') as src:
        for i in changed:
            pos=start+(i//2048)*2352
            src.seek(pos)
            s=src.read(2352)
            assert s[46:2064]==original_movie[i:i+2018] and sector(s)==s
            changes[pos]=sector(s[:46]+english[i:i+2018]+s[2064:])
    print(len(edits),'strings',list(edits.items())[:2],len(changes),'sectors',flush=True)
    if '--write' not in sys.argv:return
    toc=read(45000,316)
    starts=[0,1100]+[int.from_bytes(toc[i:i+3],'little')-150 for i in range(260,316,4)]
    for root in [Path('work/clean'),out]:
        root.mkdir(exist_ok=True)
        lines=['16']
        for i,(p,lba) in enumerate(zip(tracks,starts)):
            t=root/f'track{i+1:02}.bin'
            gap=225 if i==15 else 0 if i in (0,2) else 150
            lines.append(f'{i+1} {lba} {4 if i in (0,2,15) else 0} 2352 {t.name} {2352*gap}')
            if not t.exists() or t.stat().st_size!=p.stat().st_size:copyfile(p,t)
            elif i==15 and root==out:
                with p.open("rb") as src,t.open("r+b") as dest:
                    src.seek(base)
                    dest.seek(base)
                    dest.write(src.read(584*2352))
                    for start,asset in textures.items():
                        src.seek(start)
                        dest.seek(start)
                        dest.write(src.read(((len(asset)+2047)//2048)*2352))
        (root/'MH.gdi').write_text('\n'.join(lines)+'\n')
    with t.open('r+b') as dest:
        for pos,s in changes.items():
            dest.seek(pos)
            dest.write(s)
        dest.seek(base)
        actual=b''.join(dest.read(2352)[16:2064] for _ in range(0,len(d),2048))[:len(d)]
        assert actual==buf
        for start,asset in textures.items():
            dest.seek(start)
            assert b''.join(dest.read(2352)[16:2064] for _ in range(0,len(asset),2048))[:len(asset)]==asset
        for off,en in edits.items():assert actual[loc.get(int(off,16),int(off,16)):].split(b'\0',1)[0]==en.encode('cp932')
    print('verified',hashlib.sha256(actual).hexdigest())
if __name__=='__main__':build({k:v for p in Path('work/translation/en').glob('*.en.json') for k,v in json.loads(p.read_text()).items()})

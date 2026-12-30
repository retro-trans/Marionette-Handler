from pathlib import Path
from collections import Counter
import hashlib,json,sys
tracks=sorted(Path('.').glob('Marionette Handler (Japan) (Track ??).bin'))
last=549150-tracks[-1].stat().st_size//2352
def read(l,n):
    t,b=(15,last) if l>=last else (2,45000)
    assert l>=b
    with tracks[t].open('rb') as f:
        f.seek((l-b)*2352)
        d=f.read((n+2047)//2048*2352)
        assert len(d)//2352*2048>=n
        return b''.join(d[i+16:i+2064] for i in range(0,len(d),2352))[:n]
def walk(path='',l=45020,n=4096):
    d=read(l,n)
    i=0
    while i<n:
        if not d[i]:
            i+=1
            continue
        a=d[i:i+d[i]]
        i+=len(a)
        name=a[33:33+a[32]]
        if name in (b'\0',b'\1'):continue
        p=path+name.decode().split(';')[0]
        x,y=[int.from_bytes(a[k:k+4],'little') for k in (2,10)]
        if a[25]&2:yield from walk(p+'/',x,y)
        else:yield p,x,y
if __name__=='__main__':
    files=list(walk())
    print(last,read(last+225,16),len(files),Counter(Path(p).suffix for p,x,y in files),files[:12])
    if '--write' in sys.argv:
        for p,x,y in files:
            dest=Path('work/source')/p
            assert dest.resolve().is_relative_to(Path('work/source').resolve())
            dest.parent.mkdir(exist_ok=True,parents=True)
            data=read(x,y)
            if p=="1ST_READ.BIN":assert data[44:47]==b"Lib" or b"Lib Handle Start" in data[:100]
            dest.write_bytes(data)
        Path('docs/files.json').write_text(json.dumps(files,indent=1))
        Path('docs/source.sha256').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in tracks))

from pathlib import Path
import sys,os,json,hashlib,time
sys.path.insert(0,'E:/Projects/retro-trans-tools')
from retro_trans import dcp
root=Path('work').resolve()
stage=root/'dcp'/str(time.time_ns())
patch=root/'output/Marionette-Handler-English-0.1.3.dcp'
def normalize(folder):
    work=stage/folder
    work.mkdir(parents=True)
    rows=['16']
    for line in (root/folder/'MH.gdi').read_text().splitlines()[1:]:
        n,l,k,size,p,offset=line.split()
        src=root/folder/p
        out=work/p
        if not int(offset):os.link(src,out)
        elif folder=='output' and n!='16':os.link(stage/'clean'/p,out)
        else:
            with src.open('rb') as f,out.open('xb') as g:
                f.seek(int(offset))
                while chunk:=f.read(4194304):g.write(chunk)
        rows.append(' '.join([n,l,k,size,p,'0']))
    dest=work/'MH.gdi'
    dest.write_text('\n'.join(rows)+'\n')
    return str(dest)
print(dcp.engine(),stage,patch,flush=True)
if '--write' not in sys.argv:sys.exit()
source=normalize('clean')
target=normalize('output')
temp=stage/'test.dcp'
print(dcp.run('build',dict(source=source,target=target,output=str(temp)),stage/'build'),flush=True)
out=stage/'replay'
out.mkdir()
result=dcp.run('apply',dict(source=source,patch=str(temp),output=str(out),format='GDI'),stage/'apply')
print(result,flush=True)
gdi=next(out.rglob('*.gdi'))
def inspect(image,name):
    folder=stage/name
    dcp.run('inspect',dict(source=str(image),workspace=str(folder),extracted=str(folder/'files')),folder)
    base=folder/'files'
    return {p.relative_to(base).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in base.rglob('*') if p.is_file()}
left=inspect(target,'expected')
right=inspect(gdi,'actual')
diff=sorted(k for k in set(left)|set(right) if left.get(k)!=right.get(k))
print(len(left),len(right),diff[:10],flush=True)
assert len(left)>=1114 and not set(diff)-{'bootsector/IP.BIN'}
if diff:
    a,b=[(stage/x/'files/bootsector/IP.BIN').read_bytes() for x in ['expected','actual']]
    assert a[:260]==b[:260] and a[316:]==b[316:]
os.replace(temp,patch)
print('Verified',patch,hashlib.sha256(patch.read_bytes()).hexdigest())

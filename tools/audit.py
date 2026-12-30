"""Audit every physical track and every changed Mode 1 sector."""
from build import *
def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
checks=Path('docs/source.sha256').read_text().splitlines()
files=json.loads(Path('docs/files.json').read_text())
textures=set(json.loads(Path('work/ui/labels.json').read_text()))
allowed={l+i:name for name,l,size in files if name in ('1ST_READ.BIN','TEST.SFD') or name.split('.')[0] in textures for i in range((size+2047)//2048)}
print('Checking all 16 tracks. Allowed differences:',sorted(set(allowed.values())),flush=True)
if '--check' in sys.argv:
    audit={}
    for n,t in enumerate(tracks,1):
        orig=Path(f'work/clean/track{n:02}.bin')
        test=out/orig.name
        sha=checks[n-1].split()[0]
        assert digest(orig)==sha
        target=digest(test)
        audit[test.name]=target
        if n<16:assert target==sha
        else:
            changes=Counter()
            with orig.open('rb') as a,test.open('rb') as b:
                for i in range(t.stat().st_size//2352):
                    u,v=a.read(2352),b.read(2352)
                    if u!=v:
                        assert u[:16]==v[:16] and sector(v)==v
                        changes[allowed[i+last]]+=1
                assert not a.read(1) and not b.read(1)
            print(changes,sum(changes.values()))
            audit['changed_sectors']=changes
    print(audit['track16.bin'])
    Path('docs/audit.json').write_text(json.dumps(audit,indent=2))

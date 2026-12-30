"""Re-read the raw test build and compare script slots by ID."""
from build import *
from program import refs
from struct import unpack_from
from vwf import render,measure
def report():
    with (out/'track16.bin').open('rb') as f:
        f.seek((548416-last)*2352)
        patched=b''.join(f.read(2352)[16:2064] for _ in range(584))[:len(d)]
    offsets={}
    for n,i in enumerate(refs):
        new=unpack_from('<I',patched,0x640fc+4*n)[0]-0x8c010000
        assert 0x53b74<=new<0x54da4 and offsets.setdefault(i,new)==new
    rows={}
    for file in sorted(Path('work/translation/en').glob('*.en.json')):
        for key,value in json.loads(file.read_text()).items():
            assert key not in rows
            i=int(key,16)
            raw=d[i:d.index(0,i)]
            jp=raw.decode('cp932')
            addr=offsets.get(i,i)
            inserted=patched[addr:patched.index(0,addr)].decode('cp932')
            assert inserted==render(i,value,jp),key
            assert re.findall('[a-z][0-9]{3}',inserted)==re.findall('[a-z][0-9]{3}',jp)
            rows[key]=dict(category=file.stem.split('.')[0],sha256=hashlib.sha256(raw).hexdigest(),target=hex(addr),
                source=jp,english=value,inserted=inserted,widths=[measure(line) for line in inserted.splitlines()])
    return rows,patched
if __name__=='__main__':
    rows,patched=report()
    print(Counter(x['category'] for x in rows.values()))
    for key,x in rows.items():
        if any(a.lower() in (key+' '+x['english']).lower() for a in sys.argv[1:] if not a.startswith('-')):print(key,x)
    for label,data in [('original',d),('built',patched)]:
        runs=[hex(i) for i,s in scan(data) if 0x52300<=i<0x80580 and re.search('[ぁ-ヿ一-龯Ａ-ｚ]{2}',s)]
        print(label,len(runs),runs[:8])
    if '--write' in sys.argv:
        Path('work/source/ui.json').write_text(json.dumps(rows,ensure_ascii=False,indent=1),encoding='utf-8')
        Path('docs/records.json').write_text(json.dumps({k:{n:v for n,v in r.items() if n not in ('source','english','inserted')} for k,r in rows.items()},indent=1))

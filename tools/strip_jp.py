"""Check that only English translation files are eligible for source control."""
from pathlib import Path
import json,re,sys
for path in Path('work/translation/en').glob('*.json'):
    data=json.loads(path.read_text(encoding='utf-8'))
    clean={key:v if isinstance(v,str) else v['english'] for key,v in data.items()}
    assert all(re.fullmatch('[a-f0-9]+',k) and v.isascii() for k,v in clean.items())
    print(path.name,len(clean),next(iter(clean.items())))
    if not path.name.endswith('.en.json') and '--write' in sys.argv:
        dest=path.with_suffix('.en.json')
        if dest.exists():raise FileExistsError(dest)
        dest.write_text(json.dumps(clean,indent=2))

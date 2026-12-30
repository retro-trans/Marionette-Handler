from atlas import *
from labels import compile_labels
for name,items in json.loads(Path('work/ui/labels.json').read_text()).items():
    data=compile_labels(name,items)
    print(name,len(data))
    if '--write' in sys.argv:Image.fromarray(decode(data,16)).save('work/built_'+name+'.png')

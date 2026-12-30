from disc import *
import re
d=Path('work/source/1ST_READ.BIN').read_bytes()
def scan(data):
    for m in re.finditer(rb'[^\0]+',data):
        try:s=m[0].decode('cp932')
        except UnicodeError:continue
        if re.search('[ぁ-ヿ一-龯Ａ-ｚｦ-ﾟ]',s) and all(c.isprintable() or c in '\n\r\t　' for c in s):yield m.start(),s
if __name__=='__main__':
    rows=list(scan(d))
    rows=[(i,s) for i,s in rows if re.search("[ぁ-ヿ一-龯Ａ-ｚ]",s)]
    for i,s in rows:
        if int(sys.argv[1],16)<=i<int(sys.argv[2],16): print('%x'%i,repr(s))

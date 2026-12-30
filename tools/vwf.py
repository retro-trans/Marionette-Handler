from inspect_ui import d
import re
WIDTH=0x5235c
def measure(s):
    total=0
    for x in re.findall(r'[a-z]\d{3}|.',s):
        if len(x)>1:
            if x.startswith('n'):total+=66
            elif x.startswith('x'):total=int(x[1:])-180
        elif ord(x)>255:total+=24
        elif x=='a':total+=160
        else:
            assert 32<=ord(x)<96,x
            total+=d[WIDTH+ord(x)-32]+2
    return total
def render(i,en,jp):
    if i in (0x580e8,0x58104,0x58124,0x58128,0x584a8,0x584b4,0x584c0,0x584c8):return "".join(chr(ord(c)+0xfee0) for c in en.upper())
    if jp.startswith('aさん'):assert en.startswith('a,')
    text=re.sub(r'[a-z]\d{3}|^a(?=,)|.',lambda m:m[0] if len(m[0])>1 or m[0]=='a' and m.start()==0 and jp.startswith('aさん') else m[0].upper(),en)
    if not 0x66014<=i<0x76620:return text
    result=[]
    for line in text.split('\n'):
        row=''
        for word in line.split(' '):
            candidate=(row+' '+word).strip()
            if measure(candidate)>425 and row:
                result.append(row)
                row=word
            else:row=candidate
        assert measure(row)<=550,row
        result.append(row)
    return '\n'.join(result)

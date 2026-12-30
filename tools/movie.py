from pathlib import Path
import re,sys
path=Path('work/source/TEST.SFD')
data=path.read_bytes()
packets=[i+30 for i in range(0,len(data),2048) if data[i+15]==224]
es=b''.join(data[i:i+2018] for i in packets)
pics=[m.start() for m in re.finditer(b'\x00\x00\x01\x00',es)]
def kind(e,i):return 'XIPB'[(e[i+5]>>3)&7]
import subprocess
def encode(q):
    vf=['trim=start_frame=1170:end_frame=3076','setpts=N*1001/30000/TB']
    def add(s,a=12,b=242):
        vf.append(s+f":enable='between(n,{a},{b})'")
    def box(x,y,w,h,a=12,b=242):
        add(f'drawbox=x={x}:y={y}:w={w}:h={h}:color=black:t=fill',a,b)
    def title(x,y,size,t,a=12,b=242,c='white'):
        add(f"drawtext=fontfile=arialbd.ttf:text='{t}':fontsize={size}:fontcolor={c}:x={x}:y={y}",a,b)
    box(0,6,178,22);box(0,26,100,32);box(244,5,76,47)
    box(216,182,104,34);box(134,214,186,20)
    title(6,10,13,'Configuring equipment')
    title(5,30,22,'Stand by')
    title(252,10,12,'READY IN',c='0x98E8FF')
    for k in range(8):
        title(259,26,22,f'{8-k} s',max(12,9+30*k),min(242,38+30*k))
    title(221,188,22,'Stand by')
    title(158,217,13,'Configuring equipment')
    box(174,94,146,76,243,250)
    title(180,105,21,'Equipment',243,250)
    title(180,132,21,'ready.',243,250)
    # Camera playback overlay. Keep the timer and red viewfinder lines.
    pauses=[(1477,1526),(1701,1750),(1830,1882),(2048,2110),(2248,2298),(2388,2452)]
    box(274,199,38,9,251,1896)
    cursor=1421
    for lo,hi in pauses+[(3067,3066)]:
        if lo>cursor:title(282,200,8,'PLAY',cursor-1170,lo-1171,'0xFF9977')
        if hi>=lo:title(279,200,8,'PAUSE',lo-1170,hi-1170,'0xFF9977')
        cursor=hi+1

    return subprocess.check_output(['ffmpeg','-loglevel','error','-i',str(path.resolve()),'-vf',','.join(vf),'-an','-r','30000/1001','-vcodec','mpeg1video','-sc_threshold','1000000000','-bf','2','-g','15','-threads','1','-q:v',str(q),'-f','mpeg1video','-'],cwd='C:/Windows/Fonts')
def chunks(q):
    v=encode(q)
    pos=[m.start() for m in re.finditer(b'\x00\x00\x01\x00',v)]
    assert len(pos)==1906,len(pos)
    for i,p in enumerate(pos[:-1]):
        j=1170+i
        if j !=1180 and not 1183<=j<=3069:continue
        assert kind(v,p)==kind(es,pics[j]),(j,p)
        stop=pos[i+1]
        if v[stop-8:stop-4]==b'\0\0\1\xb8':stop-=20
        yield j,v[p:stop]
def budget(j):
    return pics[j+1]-pics[j]-(8 if kind(es,pics[j+1])=='I' else 0)
def compile_movie():
    seq=bytearray(es)
    changed=set()
    for q in [3,4,5,6,7,8]:
        by_id=dict(chunks(q))
        for first in [1180]+list(range(1183,3073,15)):
            if first in changed:continue
            group=[j for j in by_id if first<=j<first+(3 if first==1180 else 15)]
            if any(len(by_id[j])>budget(j) for j in group):continue
            for j in group:
                start=pics[j]
                picture=bytearray(by_id[j])
                if j==1180:picture[5]=es[start+5]
                assert picture[:5]==es[start:start+5] and picture[5]>>3==es[start+5]>>3
                seq[start:start+budget(j)]=picture.ljust(budget(j),b'\0')
                changed.add(j)
        if len(changed)==1888:break
    assert len(changed)==1888
    output=bytearray(data)
    for n,pos in enumerate(packets):
        assert data[pos-1]==15 or data[pos-12]==96 or data[pos-7]==96
        output[pos:pos+2018]=seq[n*2018:(n+1)*2018]
    assert len(data)==len(output) and pics==[m.start() for m in re.finditer(b'\0\0\1\0',seq)]
    print('Replaced',len(changed),'pictures in',len(pics),'kept all packet offsets')
    return output
if __name__=='__main__':
    output=compile_movie()
    if '--write' in sys.argv:Path('work/english.sfd').write_bytes(output)

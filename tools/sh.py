import capstone as c,sys
from inspect_ui import d
a,b=[int(x,16) for x in sys.argv[1:]]
cs=c.Cs(c.CS_ARCH_SH,c.CS_MODE_SH4)
for i in range(a,b,2):
    for ins in cs.disasm(d[i:i+2],i):
        print('%x'%i,ins.mnemonic,ins.op_str)

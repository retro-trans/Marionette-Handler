from pathlib import Path
import tempfile,sys,subprocess
root=Path('E:/Projects/flycast')
play=Path('M:/Moved/.codex/skills/flycast-ai/scripts/play.py')
hook="""elseif op == "stick" then
        local x,y,t=arg:match("^(-?%d+) (-?%d+) (%d+)$")
        pad.setAxis(1,1,tonumber(x))
        pad.setAxis(1,2,tonumber(y))
        local ok, hit=pcall(emu.advance,number(t,36000))
        pad.setAxis(1,1,0)
        pad.setAxis(1,2,0)
        assert(ok,hit)
        return stop(hit)
    """
needle='elseif op == "press" then'
lua=(root/'tools/headless.lua').read_text()
assert lua.count(needle)==1
if '--run' not in sys.argv:print(hook);sys.exit()
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)
    (path/'mh.lua').write_text(lua.replace(needle,hook+needle))
    script=play.read_text().replace('root / "tools/headless.lua"',repr(str(path/'mh.lua')))
    script=script.replace('lua = '+repr(str(path/'mh.lua')),'lua = Path('+repr(str(path/'mh.lua'))+')')
    (path/'play.py').write_text(script)
    sys.exit(subprocess.call([sys.executable,'-u',path/'play.py','work/output/MH.gdi','--root',root,*sys.argv[2:]]))

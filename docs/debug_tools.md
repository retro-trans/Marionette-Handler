# Debugging Marionette Handler 0.1.3

Use the project root and Python 3.11. Run tools/play.py without arguments to inspect the analog hook. It extends the installed silent headless Flycast controller in a temporary directory. Each run uses an isolated profile. No visible emulator, network port or modified emulator install is needed.

~~~powershell
$env:PYTHONIOENCODING='utf8'
py -3.11 tools/inspect_ui.py 71780 71d90
py -3.11 tools/verify.py 71784
py -3.11 tools/verify.py "Move forward"
py -3.11 tools/sh.py 6ba4 6bf4
py -3.11 tools/pvr.py MARCS01 SK_HOST_SELECT --write
Get-Content tools/start.txt | py -3.11 tools/play.py --run
Get-Content tools/checkout.txt | py -3.11 tools/play.py --run
py -3.11 tools/play.py --run
~~~

start.txt reaches name entry. checkout.txt includes registration, a shop purchase, programming, simulation, trial preview and exit. Use the printed output directory for session.log, PNGs and profile/data/T2201M_vmu_save_A1.bin. Pass --seed followed by that VMU path after --run for a cold load. The controller accepts stick X Y frames with signed 16-bit axes, press A 6, advance 30, shot and quit. Send save 1 and load 1 for an exploratory state within a single build. No savestates are required or distributed. Restart from disc after edits.

## Observed renderer

|Address or file offset|Meaning|
|---|---|
|8C010000|Executable load base. Add a file ID to obtain its original RAM address.|
|8C0902F4|First visible byte of the memory-card selection prompt after its RGB prefix.|
|8C0172EE|Read observed using watch r 0x8c0902f4 1 then continue 10 and regs in Single Mode.|
|8C016BC0–8C016BEE|Lowercase command dispatch. Lowercase prose can suppress output.|
|8C0171E4–8C017220|ASCII range check and native proportional advance.|
|5235C|64 one-byte glyph widths for ASCII 32 through 95. Add two pixels.|
|640FC–6431B|Little-endian help pointers into original 53B74–54DA3 storage. Repacked on four-byte boundaries.|
|66014 and 66828|Navigator text groups, 516-byte stride with a separate four-byte field. Preserve each record and its original address.|
|7BA28, 7E7A0, 801A8|File, tournament and system tables with 90, 64 and 160-byte slots.|

The compiler preserves command order and uses the original line breaks before wrapping navigator text at 425 pixels. It budgets 160 pixels for an entered name and 66 for numeric substitutions. These are estimates. The system message area allows about 567 pixels and the editor help line about 592. See work/ui/screens.json. The compiler reuses each texture codebook and changes only the indexed tiles for translated labels. tools/labels.py --write regenerates the layout. tools/program.py --write regenerates English chip help. Review dry runs first.

No verified per-frame input hook, thread halt, spare RAM, safe interpreter injection or hot reload is available. Avoid live writes to the program, graphics buffers or script context. The supported preview is input replay from a clean boot. tools/verify.py --write stores local source and inserted strings in work/source/ui.json. docs/records.json excludes Japanese script text.

## Texture and opening checks

Use py -3.11 tools/atlas.py --write to index standalone and archived PowerVR images and generate contact sheets. The columns in docs/textures.json give the path, image number, PVRT offset, pixel format, layout, width, height and distinct image ID. Use py -3.11 tools/preview.py --write to render translated atlases from work/ui/labels.json. The compiler regenerates affected mipmap cells and reuses the original codebooks.

Use py -3.11 tools/movie.py --write to preview work/english.sfd. The disc compiler runs the same encoder directly. It tries several MPEG-1 quantizer settings, keeps each group within the original picture budgets and checks the packet positions. FFmpeg must support drawtext. See work/ui/intro.json for caption frames. To check decoding, run the following command.

~~~powershell
ffmpeg -v error -xerror -i work/english.sfd -map 0:v -vf setpts=N*1001/30000/TB -f null -
~~~

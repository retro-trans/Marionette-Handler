# Editing the English patch

Run commands in PowerShell at the repository root. Use Python 3.11 on Windows and keep FFmpeg on PATH. The compiler reads Arial Bold and Arial Narrow Bold from the Windows Fonts directory. Capstone with SH-4 support is optional for disassembly.

~~~powershell
py -3.11 -m pip install numpy pillow
$env:PYTHONIOENCODING='utf8'
Get-Content docs/source.sha256 | ForEach-Object {
    $expected, $file = $_ -split '  ', 2
    if ((Get-FileHash -LiteralPath $file -Algorithm SHA256 -ErrorAction Stop).Hash -ne $expected) { throw $file }
}
py -3.11 tools/disc.py
py -3.11 tools/disc.py --write
~~~

Check the 16 original BIN files before extracting. Extraction regenerates the manifest from your own copy. Keep the original disc files, extracted data and local builds out of Git.

## Edit and review

Edit only the English value for each hexadecimal key in [the English tables](../work/translation/en). Keep control codes such as `r020g020b020`, placeholders and explicit line breaks in their original order. Check the [glossary](../work/glossary/en.json). Review meaning first, then clarity and voice, then spelling, punctuation, numbers and fit on screen.

The renderer converts prose to uppercase. Most strings have fixed byte limits. Shorten an overflowing line and check it in context. The compiler repacks programming help and updates its pointers. Editing tools/program.py and running it with --write replaces program.en.json, so keep any manual edits in sync. For graphical labels change tools/labels.py and run it with --write to regenerate the layout. Review [movie and texture checks](debug_tools.md) for additional instructions.

~~~powershell
py -3.11 tools/build.py
py -3.11 tools/build.py --write
py -3.11 tools/verify.py --write
py -3.11 tools/verify.py 801a8
py -3.11 tools/audit.py --check
py -3.11 tools/strip_jp.py
~~~

The source and inserted strings in work/source/ui.json are for local review. Commit only English *.en.json translation files. Run tools/strip_jp.py --write if creating new English copies from working tables. The script refuses to overwrite existing English copies.

## Package and test

Keep the raw package local. It includes the disc boot header. For v0.8.0 we copied only the 19 xdelta entries from the verified 0.1.3 package to a new ZIP, added the patch metadata from DCP-AUTOMATIC.json as its UTF-8 ZIP comment and used the .dcp extension. Verify the result against the original CUE and all 16 BIN tracks in Retro Trans Automatic before distributing it.

Packaging uses the local Retro Trans tools checkout at E:/Projects/retro-trans-tools with the bundled Windows DCP engine. Adjust the import path in tools/package.py if necessary. Allow several GB for staging on one volume. Do not modify the hard-linked staging tracks.

~~~powershell
py -3.11 tools/package.py
py -3.11 tools/package.py --write
~~~

This builds the patch in staging, applies it to the clean GDI, extracts both the rebuilt and replayed discs, and verifies file hashes. It permits boot-sector differences only inside the TOC table. The verified DCP goes into work/output. Cold boot the replay GDI in work/dcp under the latest staging directory and follow the [playtest route](playtest.md). Keep each test profile separate from personal saves.

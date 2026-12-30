# Marionette Handler — translation project

An English fan translation of *Marionette Handler* for Sega Dreamcast. The project supports the Japanese retail GD-ROM, **T2201M V1.002** (26 June 1999).

## Contribute

Help proofread the navigator’s dialogue, check short labels in the programming editor, or play beyond the first three trials. Share feedback on the [Retro Trans Discord](https://discord.gg/nZBZfTDfCP). For a bug report, include the build number, the screen, how you got there, and a screenshot if possible.

## Play it

**No patch has been published yet.** Local build 0.1.3 translates menus, programming help, MARCS dialogue, shop and trial text, and the opening movie captions. The Japanese name keyboards remain available. Select **ABC** to enter Latin letters.

### Apply

| Source | Local patch filename |
| --- | --- |
| Japan, T2201M V1.002, 16 tracks | `Marionette-Handler-English-0.1.3.dcp` |

The verified 0.1.3 patch has SHA-256 `639025898375f0a576375f2d300a869c912d21b620aaf48aecd4387cae90228f`. The filename and hash identify the test artifact. This repository contains no patch download.

1. Check your own 16 BIN tracks against the [source checksums](docs/source.sha256). The build tools expect the filenames listed there and the matching CUE.
2. To reproduce the patch test, follow [Translate it](#translate-it) and the [packaging steps](docs/editing.md#package-and-test). The Retro Trans DCP engine applies the patch to a clean GDI with the track offsets normalized and writes a new GDI.
3. Open the resulting GDI with its tracks beside it in Flycast. If you built directly from this repository, you can also play `work/output/MH.gdi` without applying a patch.

Back up your VMU before testing. A VMU from 0.1.1 loaded in 0.1.3. The three trial records also survived a restart on 0.1.3. Compatibility with all Japanese saves is unverified.

## Check the translation

After building, run the following command from the project root.

~~~powershell
py -3.11 tools/verify.py 801a8
~~~

This reads the controller prompt from your disc files and shows the original, English draft, inserted text and estimated line width. Use a different [record ID](docs/records.json) to review another line. Keep the extracted Japanese text local.

## Translate it

Follow the [editing guide](docs/editing.md) for setup and source verification. On Windows with the original tracks in the project root, extract the files first.

~~~powershell
py -3.11 tools/disc.py --write
~~~

Edit a value in the [English tables](work/translation/en), preserving the key and formatting commands. Rebuild and verify the text and changed disc sectors.

~~~powershell
py -3.11 tools/build.py --write
py -3.11 tools/verify.py --write
py -3.11 tools/audit.py --check
~~~

## What is here

| Path | Purpose |
| --- | --- |
| [work/translation/en](work/translation/en) | English messages and programming help by original offset |
| [work/glossary](work/glossary) | Names, terminology and editorial choices |
| [work/ui](work/ui) | Label coordinates, screen geometry and movie caption timing |
| [tools](tools) | Disc extraction, text and texture compilation, packaging and test routes |
| [docs](docs) | Source hashes, file inventory, renderer notes and test results |

## Using these tools

The build uses Windows, Python 3.11, NumPy, Pillow, FFmpeg with drawtext and MPEG-1 encoding, and the Windows Arial Bold and Arial Narrow Bold fonts. Packaging additionally needs the Retro Trans DCP engine. See the [debugging guide](docs/debug_tools.md) for optional Flycast automation and the [playtest notes](docs/playtest.md) for the three-trial route.

## Do not sell this

Keep this fan translation free. Players supply their own copy of the game. Do not distribute disc images, extracted game data or patched game files.

## Credits

- **pow** — project lead
- **Micronet** — original game
- **OpenAI Codex** assisted with translation, editing, tools and emulator testing.
- The project uses Retro Trans for DCP packaging, Flycast for testing, FFmpeg for movie captions, and Pillow and NumPy for texture work. The Windows fonts are supplied by the builder.

## Status

Build 0.1.3 verifies 465 text records and edits 222 graphic regions across 17 textures. The counts include repeated labels and display data. Human proofreading coverage has not been measured.

Playtesting covered registration, shopping, programming, simulation, the first three Class D trials and a VMU reload. Later ranks, multiplayer tournament brackets and real hardware still need testing. See the [coverage report](docs/coverage.md) and [changelog](CHANGELOG.md).

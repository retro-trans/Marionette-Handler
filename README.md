# Marionette Handler — translation project

An English fan translation of *Marionette Handler* for Sega Dreamcast. The project supports the Japanese retail GD-ROM, **T2201M V1.002** (26 June 1999).

## Contribute

Help proofread the navigator’s dialogue, check short labels in the programming editor, or play beyond the first three trials. Share feedback on the [Retro Trans Discord](https://discord.gg/nZBZfTDfCP). For a bug report, include the build number, the screen, how you got there, and a screenshot if possible.

## Play it

[Download v0.8.0](https://github.com/retro-trans/Marionette-Handler/releases/tag/v0.8.0)

The English patch covers menus, programming help, MARCS dialogue, shopping, trials and opening movie captions. The Japanese name keyboards remain available. Select **ABC** to enter Latin letters.

### Apply

1. In [Retro Trans](https://github.com/retro-trans/retro-trans-tools/releases), refresh the catalog and open **Automatic**. Select your original Japanese CUE with all 16 BIN files beside it. Check that Marionette Handler English 0.8.0 appears.
2. Choose **GDI** and a new output folder. Select **Patch**, then open the resulting GDI in Flycast with its tracks beside it.

For manual patching, download the DCP below. In the **DCP** tab, select the same original CUE and the downloaded patch, choose GDI and a new output folder, then select **Patch**.

| Platform | Edition or DLC | Required input | Patch |
| --- | --- | --- | --- |
| Dreamcast | Japan, T2201M V1.002 | Original CUE + 16 BIN tracks | [Marionette-Handler-English-0.8.0.dcp](https://github.com/retro-trans/Marionette-Handler/releases/download/v0.8.0/Marionette-Handler-English-0.8.0.dcp) |

Check the tracks against [SOURCE-SHA256.txt](https://github.com/retro-trans/Marionette-Handler/releases/download/v0.8.0/SOURCE-SHA256.txt) and the downloads against [SHA256SUMS.txt](https://github.com/retro-trans/Marionette-Handler/releases/download/v0.8.0/SHA256SUMS.txt). Back up your VMU first. The 0.1.3 test build loaded a 0.1.1 save and retained three trial records after a restart. Compatibility with Japanese saves remains unverified.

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

Version 0.8.0 carries forward the tested 0.1.3 game content. The build verifies 465 text records and edits 222 graphic regions across 17 textures. The counts include repeated labels and display data. Human proofreading coverage has not been measured.

Playtesting covered registration, shopping, programming, simulation, the first three Class D trials and a VMU reload. Later ranks, multiplayer tournament brackets and real hardware still need testing. See the [coverage report](docs/coverage.md) and [changelog](CHANGELOG.md).

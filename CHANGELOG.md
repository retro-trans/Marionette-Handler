# Changelog

## 0.8.0

- First public English patch for the Japanese Dreamcast release, T2201M V1.002. Game content matches local build 0.1.3.
- Added Retro Trans Automatic support for original CUE/BIN input and GDI output. The release uses the player's own boot sector and includes 19 file deltas.

## 0.1.3

- Cleared two residual rows under the shared Details button. Verified Unit, Weapons, Parts and Service in Flycast.
- Replayed registration and Class D tests 1–3, including the failure path, a programming change and a successful VMU reload. See the [playtest report](docs/playtest.md).
- Tested the local DCP against a clean image and compared the 1,114 game files.

## 0.1.2

- Separated Main weapon and Details in the MARCS sprite sheet. Retesting showed a few remaining pixels beneath the button.
- Shortened file confirmations to fit the display and translated the two RESULT captions on trial outcomes.
- Added 0.1.2 patch verification and before-and-after captures in the playtest folder.

## 0.1.1

- Translated the opening equipment notices, countdown and camera playback indicators. Re-encoded the affected picture groups in place and preserved the movie audio.
- Added six date and numeric display records. Kept the original Japanese keyboard and user-entered names available.
- Expanded the graphic translation to 220 regions in 16 textures, including startup, login, tournament, file management and MARCS labels. Updated reduced-resolution copies where present.
- Indexed 819 textures, including archive entries. Added the movie compiler, texture review tools and Flycast screenshots. See docs/coverage.md for test results and limits.

## 0.1.0

- Added local Dreamcast CUE/BIN extraction, source checksums, executable and PVR importers, and raw-sector validation.
- Added 459 English records, a glossary and 191 texture regions. Integrated the native proportional font with command-aware compilation and line wrapping.
- Added a muted Flycast analog controller, replay routes, screenshots, record lookup and clean DCP application checks.
- Tested registration, purchasing, programming, a battle simulation, a trial preview and ordinary VMU reload. See docs/coverage.md for limitations. This build is partial and unpublished.

# 0.1.3 coverage and test record

## Scope

English for the Japanese retail Dreamcast GD-ROM, T2201M V1.002. The IP header identifies one disc and 1ST_READ.BIN. No other edition or add-on was provided. The source remained read-only. See files.json for all 1,114 filesystem entries and source.sha256 for all 16 BIN checksums.

## Text verification

All 465 translated executable records were read back from the rebuilt sectors and compared with their compiled English, including all 136 programming pointer slots. The table has 134 distinct help strings, one duplicate reference and a blank. Offsets below are hexadecimal original executable IDs. records.json records the target offset, original fingerprint and estimated line widths for each ID.

|Group|Records|Examples|
|---|---:|---|
|Program|134|Movement, branching, radar and editor commands|
|Navigator|122|Equipment, inventory, rest reminders, greetings and tournament outcomes|
|Stats|70|Parts, measurements, trial rules and objectives|
|Shop|63|Purchases, repair supplies and competitions|
|Modes|39|Tournament setup and file operations|
|Login|24|Name input, keyboard tabs, file list and errors|
|Dates|6|Birthday input, number sets and save dates|
|System|6|Controller, VMU, new file and start|
|Trial grid|1|Eight test labels and their time and step controls|

The texture compiler processes 222 rectangles in 17 PVR files. Rectangles include split words, repeated button states, erasures and individual characters. They are not a count of distinct phrases. work/ui/labels.json gives the binary font layout. The native font uses proportional uppercase letters. HIRA, KATA, KAN and ABC use full-width Latin glyphs because the tab renderer rejected ASCII.

## Review notes

The 122 populated navigator slots were read in order, including adjoining equipment instructions and the transitions from idle speech to greetings and tournament results. Accuracy review retained the direction of shop deliveries and the half-prize qualification at 76218. The name token at 71784 and in greetings replaces the honorific with direct address. The editorial pass kept the navigator conversational and increasingly concerned from 6F33C to 6FD50. The separate idle lines at 6FF54 and 70158 retain their pauses. Proofreading checked numerals, controls, apostrophes and spelling. The high-balance message at 6F138 spells out the ten-thousand multiplier. Its runtime layout still needs visual review. All Load now fits a single line. Renumbering was also checked on a disposable copy. Multi-card transfers require separate review. Short labels use abbreviations, including S.G. for specific gravity.

The null-separated CP932 heuristic in 52300–80580 found 475 multi-character candidates before rebuilding and 51 afterward. Counts include font sets and omit text adjacent to binary data. Twenty hits at 54011–54D74 are unused bytes in the repacked help pool. Four at 584A8–584C8 are full-width English. Two at 580E6 and 58104 include full-width Latin date markers. The other 25 are font repertoires, keyboard data and conversion tables at 53774, 537D4, 55054, 55CAC, 55E48, 55E60, 57A68, 58204–583F8, 5866C, 58E94, 5C5F0–5C874 and 653E0–655D0. These are retained for the original text renderer and name entry. This heuristic cannot establish complete game coverage.

## Verification

The raw GDI changes 13,729 Mode 1 sectors on track 16. Tracks 1–15 match the source hashes and all changed sectors pass EDC and ECC checks. No file grew. See audit.json. DCP SHA-256 is 639025898375f0a576375f2d300a869c912d21b620aaf48aecd4387cae90228f. Clean replay patched 19 files and added none. All 1,114 game files matched the target. The boot sector differed only within TOC1 track entries. The DCP engine changes audio LBAs and normalizes pregaps. The raw GDI preserves original layout. CD audio timing, drive behavior and real hardware remain unverified.

Muted headless Flycast passed a fresh single-player boot, new file, name, handle, birthday, navigator greeting, Basic Set purchase for 9,800, checkout confirmation, chip editing, help, simulation setup, battle and pause, return, trial list and first objective, exit and title return. A new process booted the DCP replay both without a save and with the ordinary VMU from the test run. The saved game reached Marionette naming. Configuration and File Manager were sampled separately during development. Geometry is in work/ui. Screenshots stay local.

## Graphics and movie checks

I reviewed contact sheets covering all 579 distinct texture entries across 33 standalone PVR files and 39 PVM archives, then checked the interface atlases at larger sizes. See textures.json. Scanning the model, animation, MAO, list and sound files for readable CP932 runs found binary patterns but no additional dialogue. Very small decorative lettering can escape thumbnail review.

TEST.SFD now displays English notices and camera indicators. The encoder replaces 1,888 pictures, retaining all 3,589 picture start offsets. Only video payload bytes change in the movie. FFmpeg decoded the result and Flycast played through to the title screen. The masks, text style and camera indicator timing approximate the original. Recompression can affect picture quality. Sampled credits were already in Latin letters. TESTL.SFD showed a flight sequence. Review used sampled frames and closer checks around changes of caption.

## Playtest

See the [playtest notes](playtest.md). Raw GDI 0.1.3 passed cold registration, programming, a simulation, the first three Class D trials and VMU reload. The separate Details button now uses its own texture region. The two RESULT captions in RESULT.PVR were found in gameplay and also checked on the alpha plane. Both appeared in English on success and failure. File Manager now uses short port and VMU identifiers. The patched DCP filesystem was checked against the raw GDI. The 0.1.3 DCP replay reached name entry on a fresh profile.

## Remaining test limits

Japanese input alphabets, stored names and font tables remain available. No additional untranslated player-facing message is currently identified. This does not establish that every possible display has been seen.

- Trial 1 shows a Class D tab while the scrolling text describes a Class E player aiming for D. Both follow the original data. Check the distinction at rank-up. Longer objectives, countdowns and dynamically formatted fields require testing. Some display elements share atlas cells.
- Tournament Mode was disabled on the test profile. Two registered units, tournament wins and losses, rank progression, calendar events, high balances, failed saves, multi-card transfers and endgame have not been tested. No completion percentage is assigned.

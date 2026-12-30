# Early game playtest

Tested on the Japanese T2201M V1.002 disc with English build 0.1.3. The [track audit](audit.json) identifies the test image. Headless Flycast revision ed5094e3c ran muted with isolated VMUs. See [controller setup](debug_tools.md). Once the optional controller and Flycast fork are installed, run this from the project root.

~~~powershell
Get-Content tools/three.txt | py -3.11 tools/play.py --run
~~~

The [input route](../tools/three.txt) registers a player, buys a Basic Set for 9,800, edits the program, pauses a simulation and enters Trial. The route creates its own checkpoints. It restores the two-star checkpoint after the first failed D3 attempt. The retry changes the opening instructions to turn right 15 degrees and move forward 3 m.

| Trial | Time in seconds | Steps |
| --- | ---: | ---: |
| D1 | 3 | 1 |
| D2 | 21 | 25 |
| D3 | 12 | 12 |

Separate checks confirmed that the records survived exiting MARCS and reloading the VMU in a new process. The File Manager confirmation fit on one line. Weapons and Details used separate labels, and both trial outcomes showed English RESULT captions.

The shop calendar offered the Tamura Cup. The separate title Tournament Mode stayed disabled with one loaded unit. Testing did not cover higher ranks, a two-unit bracket or real hardware. The local screenshot archive, emulator profiles and disc images are excluded.

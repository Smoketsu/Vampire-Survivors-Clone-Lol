# The three trailers (vertical 1080 x 1920, cut on the beat)

`tools/make_trailer.py` cuts a trailer from recorded gameplay and one music track; `make_specs.py` here writes the
three specs (`necropathy.json`, `gravewatch.json`, `ossuary_tactics.json`). The three checkouts sit side by side in
`/home/user`; `G` is the Godot 4.3 binary; run `$G --headless --import` once in each repository first (without the
import cache a recording is blank).

1. **Record** (footage goes to each repository's ignored `build/trailer/`):
   - Necropathy: `python3 tools/make_promo_clip.py --spec tools/trailers/necropathy_close.json --out build/trailer --work build/trailer/work`
     and the same with `necropathy_wide.json` (2.4 s shots back to back; close = 3x art scale, wide = 2x). About 25 minutes.
   - Ossuary Tactics, one 7 s fight per boss at 2x (wave, act, test board and board strength per boss are in the
     table of `make_specs.py`'s footage names: seraphine 30 covenant full 156, amaterasu 150 shogunate full 40000,
     carmilla 90 court acts45 2500, hades 240 pantheon full 2.56e9, morningstar 270 inferno acts89 1.024e10,
     vhalneth 330 eye acts1112 1.6384e11, deus 360 empire later_a 6.5536e11, gravejaw 420 primeval acts1314
     1.048576e13, greenmother 450 wild act15 4.194304e13):
     `xvfb-run -a -s "-screen 0 2560x1440x24" $G --rendering-driver opengl3 --resolution 2560x1440 --fixed-fps 30 --write-movie build/trailer/<name>.avi --quit-after 210 -- --view-board=<board> --view-wave=<wave> --view-act=<act> --view-mult=<strength> --view-speed=0 --view-seed=1`
   - Gravewatch, three maps at 3x (about 18 minutes each; the bot plays at x8, then x1 from the wave given):
     `xvfb-run -a -s "-screen 0 3840x2160x24" $G --rendering-driver opengl3 --resolution 3840x2160 --fixed-fps 30 --write-movie build/trailer/<map>.avi --quit-after <frames> -- --autotest --map=<map> --speed=8 --perf-wave=<wave> --seed=1`
     with sanctum 14 1400, maelstrom 12 1300, pandemonium 12 1300. The x1 part starts at movie second
     (first `PERF t=` value in the log) / 8.
2. **Cut**: `python3 tools/trailers/make_specs.py`, then per game
   `python3 tools/make_trailer.py tools/trailers/<game>.json <out>.mp4`. It also writes `<out>_sheet.png`, the middle
   frame of every shot: read it before sending anything.

Music: each game's own stage song (liberty_heights 140 bpm, vigrid 132 bpm, kurogane 120 bpm), started on a bar line.
Known: the main game's superhero shot (clip 6 of the close footage) is not used, a hero's name tag is drawn mirrored
when the hero faces left.

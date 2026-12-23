#!/usr/bin/env python3
"""make_trailer.py: cuts a vertical (1080 x 1920) trailer from recorded gameplay, on the beat of one music track.

Works for all three Necropathy games (the main game, Gravewatch, Ossuary Tactics): it only reads video files that
were already recorded (tools/make_promo_clip.py for the main game, Godot's Movie Maker for the other two, see
tools/trailers/README.md) and a JSON spec. Text is drawn by make_promo_clip.text_png (the games' own fonts, hard
pixels, outlined), the encode uses the same settings (H.264 high, yuv420p, CRF 14, tune animation, AAC).

Usage: python3 tools/make_trailer.py <spec.json> <out.mp4> [work dir]
Needs: python3 + Pillow, ffmpeg.

Spec (JSON; relative paths are read from the spec's "root", itself relative to the current directory):
  "root"         folder the paths below are relative to (default ".")
  "bpm"          tempo of the music (beats per minute): every shot lasts a whole number of beats
  "music"        music file (any format ffmpeg reads)
  "music_start"  second of the music the trailer starts at (0)
  "shots"        the shots, in order. A shot:
    "beats"      its length in beats (cut points are rounded to whole frames from the beat grid, so no drift)
    one picture source:
      "src"      video file, "ss" second it starts at, then ONE of
        "crop"   [x, y, w, h] (source px) cut out and enlarged to 1080 x 1920 with nearest-neighbour (keep w : h at
                 9 : 16 and 1080 / w a whole number so pixel art stays crisp); "pan": [x2, y2] slides the crop's
                 corner there over the shot
        "fit"    true: the whole frame scaled to 1080 wide in the middle, over a blurred, darkened copy that fills
                 the frame (an establishing shot of a landscape game)
      or "stack": two or three of {"src", "ss", "crop": [x, y, w, h]} shown as bands, top to bottom, with a dark
                 line between them (fights side by side): three bands of 1080 x 640 (crop w : h at 27 : 16) or two
                 bands of 1080 x 960 (crop w : h at 9 : 8)
    "flash"      false = no white flash on this shot's first frames (default: every shot but the first flashes)
    "dim"        0..1, darkens the picture (an end card behind text)
    "shade"      true: a soft dark gradient over the top SHADE_H px, so text stays readable over a busy fight
    "logo"       {"file": PNG, "y": top px, "scale": whole number} the game's logo, centred
    "texts"      text blocks as in make_promo_clip.py: {"text", "font": "jersey" | "jacquard", "size" (28 / 38 / 57
                 Jersey, 43 Jacquard), "scale", "color", "y", "from", "to"} ("from" / "to" in seconds of the shot)
Safe zone for text and logos: x 80..918, y 150..1500 (TikTok's own buttons and caption cover the rest).
"""
import json
import os
import subprocess
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_promo_clip import (text_png, run, TEXT_FADE, CRF, AAC_BITRATE, MAXRATE_MBIT, KEYINT, X264_TUNE, SWS)

W, H = 1080, 1920        # video size (px)
FPS = 30                 # frames per second of the trailer
FLASH = 0.10             # s a shot's opening white flash lasts
FIT_BLUR = 24            # blur radius (px) of the background copy behind a "fit" shot
FIT_DIM = 0.8            # brightness of that background copy (0..1; 0.45 came out black on the dark maps)
SHADE_H = 760            # height of a "shade" gradient from the top of the frame (px)
SHADE_ALPHA = 170        # its opacity at the very top (0..255), fading to 0 at SHADE_H
MUSIC_IN, MUSIC_OUT = 0.05, 1.2  # s the music fades in at the start / out at the end
VIDEO_OUT = 0.5          # s the picture fades to black at the very end
LUFS = -14               # integrated loudness target (LUFS), TikTok's level


def shot_video(root, shot, dur, first, work, n):
    """Renders shot n (dur seconds) to <work>/shot_NN.mkv (lossless RGB, 1080 x 1920, no audio); returns its path."""
    inputs, filt = [], []
    if "stack" in shot:
        bands = len(shot["stack"])  # bands in this shot
        assert bands in (2, 3), "a stack shot has two or three bands"
        band_h = H // bands         # height of one band (px): 960 for two, 640 for three
        for i, part in enumerate(shot["stack"]):
            x, y, w, h = part["crop"]
            inputs += ["-ss", "%.3f" % part["ss"], "-t", "%.3f" % (dur + 0.2), "-i", os.path.join(root, part["src"])]
            filt.append("[%d:v]fps=%d,crop=%d:%d:%d:%d,scale=%d:%d:flags=neighbor,drawbox=0:0:iw:3:color=0x140d1f:t=fill,"
                        "drawbox=0:ih-3:iw:3:color=0x140d1f:t=fill[b%d]" % (i, FPS, w, h, x, y, W, band_h, i))
        filt.append("".join("[b%d]" % i for i in range(bands)) + "vstack=inputs=%d[pic]" % bands)
        k = bands
    else:
        inputs += ["-ss", "%.3f" % shot["ss"], "-t", "%.3f" % (dur + 0.2), "-i", os.path.join(root, shot["src"])]
        if shot.get("fit"):
            filt.append("[0:v]fps=%d,split[fa][fb];[fa]scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d,"
                        "boxblur=%d,eq=brightness=%g[bg];[fb]scale=%d:-2:flags=lanczos[fg];[bg][fg]overlay=0:(H-h)/2[pic]"
                        % (FPS, W, H, W, H, FIT_BLUR, FIT_DIM - 1.0, W))
        else:
            x, y, w, h = shot["crop"]
            x2, y2 = shot.get("pan", [x, y])
            filt.append("[0:v]fps=%d,crop=%d:%d:'%d+(%d-%d)*t/%.3f':'%d+(%d-%d)*t/%.3f',scale=%d:%d:flags=neighbor[pic]"
                        % (FPS, w, h, x, x2, x, dur, y, y2, y, dur, W, H))
        k = 1
    post = ["format=rgba"]
    if shot.get("dim"):
        post.append("colorchannelmixer=rr=%g:gg=%g:bb=%g" % ((1 - shot["dim"],) * 3))
    if shot.get("flash", not first):
        post.append("fade=t=in:st=0:d=%g:c=white" % FLASH)
    filt.append("[pic]%s[v0]" % ",".join(post))
    last = "v0"
    layers = []  # (png path, y, from s, to s)
    if shot.get("shade"):
        p = os.path.join(work, "shade.png")
        col = Image.new("L", (1, SHADE_H))  # one column of alpha, top (dark) to bottom (clear), eased
        col.putdata([int(SHADE_ALPHA * (1 - y / SHADE_H) ** 1.5) for y in range(SHADE_H)])
        img = Image.new("RGBA", (W, SHADE_H), (8, 5, 14, 0))
        img.putalpha(col.resize((W, SHADE_H)))
        img.save(p)
        layers.append((p, 0, 0.0, dur))
    for i, t in enumerate(shot.get("texts", [])):
        p = os.path.join(work, "txt_%02d_%d.png" % (n, i))
        text_png(t, (W, H), p)
        layers.append((p, int(t["y"]), t.get("from", 0.0), t.get("to", dur)))
    if shot.get("logo"):
        lg = shot["logo"]
        img = Image.open(os.path.join(root, lg["file"])).convert("RGBA")
        s = int(lg.get("scale", 3))
        big = img.resize((img.size[0] * s, img.size[1] * s), Image.NEAREST)
        canvas = Image.new("RGBA", (W, big.size[1]), (0, 0, 0, 0))
        canvas.alpha_composite(big, ((W - big.size[0]) // 2, 0))
        p = os.path.join(work, "logo_%02d.png" % n)
        canvas.save(p)
        layers.append((p, int(lg["y"]), lg.get("from", 0.0), lg.get("to", dur)))
    for j, (p, y, a, b) in enumerate(layers):
        inputs += ["-loop", "1", "-framerate", str(FPS), "-t", "%.3f" % dur, "-i", p]
        fx = ["format=rgba"]
        if a > 0:
            fx.append("fade=t=in:st=%.3f:d=%.3f:alpha=1" % (a, TEXT_FADE))
        if b < dur - 0.01:
            fx.append("fade=t=out:st=%.3f:d=%.3f:alpha=1" % (max(a, b - TEXT_FADE), TEXT_FADE))
        filt.append("[%d:v]%s[t%d]" % (k + j, ",".join(fx), j))
        filt.append("[%s][t%d]overlay=x=0:y=%d:format=auto[o%d]" % (last, j, y, j))
        last = "o%d" % j
    filt.append("[%s]format=rgb24[vout]" % last)
    out = os.path.join(work, "shot_%02d.mkv" % n)
    run(["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", ";".join(filt), "-map", "[vout]", "-an",
        "-r", str(FPS), "-c:v", "ffv1", "-pix_fmt", "bgr0", "-frames:v", str(int(round(dur * FPS))), out])
    return out


def main():
    spec_path, out = sys.argv[1], sys.argv[2]
    work = sys.argv[3] if len(sys.argv) > 3 else os.path.splitext(out)[0] + "_work"
    os.makedirs(work, exist_ok=True)
    spec = json.load(open(spec_path))
    root = spec.get("root", ".")
    beat = 60.0 / spec["bpm"]  # one beat (s)
    parts, b = [], 0           # shot files; beats so far
    for n, shot in enumerate(spec["shots"]):
        f0 = int(round(b * beat * FPS))  # first frame of this shot on the beat grid
        b += shot["beats"]
        f1 = int(round(b * beat * FPS))
        parts.append(shot_video(root, shot, (f1 - f0) / FPS, n == 0, work, n))
        print("[shot %02d] %.2f s" % (n, (f1 - f0) / FPS))
    total = f1 / FPS
    lst = os.path.join(work, "list.txt")
    open(lst, "w").write("".join("file '%s'\n" % os.path.abspath(p) for p in parts))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst,
         "-ss", "%.3f" % spec.get("music_start", 0), "-t", "%.3f" % total, "-i", os.path.join(root, spec["music"]),
         "-filter_complex",
         "[0:v]fade=t=out:st=%.3f:d=%g,scale=%d:%d:%s:out_color_matrix=bt709,format=yuv420p[v];"
         "[1:a]afade=t=in:d=%g,afade=t=out:st=%.3f:d=%g,loudnorm=I=%d:TP=-1.5:LRA=11,aresample=48000[a]"
         % (total - VIDEO_OUT, VIDEO_OUT, W, H, SWS, MUSIC_IN, total - MUSIC_OUT, MUSIC_OUT, LUFS),
         "-map", "[v]", "-map", "[a]", "-r", str(FPS), "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p",
         "-tune", X264_TUNE, "-crf", CRF, "-maxrate", "%dM" % MAXRATE_MBIT, "-bufsize", "%dM" % (2 * MAXRATE_MBIT),
         "-g", str(KEYINT), "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
         "-c:a", "aac", "-b:a", AAC_BITRATE, "-movflags", "+faststart", "-t", "%.3f" % total, out])
    # Contact sheet: the middle frame of every shot, to check the cut by eye.
    cols = 6                                    # frames per row of the sheet
    rows = (len(parts) + cols - 1) // cols      # rows of the sheet
    sheet = Image.new("RGB", (cols * 270, rows * 480), (20, 13, 31))
    t = 0.0
    for n, shot in enumerate(spec["shots"]):
        d = shot["beats"] * beat
        png = os.path.join(work, "mid_%02d.png" % n)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "%.3f" % (t + d * 0.5), "-i", out, "-frames:v", "1", png], check=True)
        sheet.paste(Image.open(png).resize((270, 480), Image.LANCZOS), ((n % cols) * 270, (n // cols) * 480))
        t += d
    sheet.save(os.path.splitext(out)[0] + "_sheet.png")
    print("[done] %s  %.1f s  %.1f MB" % (out, total, os.path.getsize(out) / 1e6))


if __name__ == "__main__":
    main()

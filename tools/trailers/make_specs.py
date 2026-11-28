#!/usr/bin/env python3
"""make_specs.py: writes the three trailer specs (tools/trailers/<game>.json) for tools/make_trailer.py.

One vertical trailer per game: Necropathy (the main game), Gravewatch (tower defense), Ossuary Tactics (auto
battler). Footage paths are relative to /home/user (the three checkouts side by side); how each recording is made
is in README.md here. Run: python3 tools/trailers/make_specs.py
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
MAIN = "Vampire-Survivors-Clone-Lol/"    # the main game's checkout
GW = "Tower-Defence-Necropathy/"         # Gravewatch's checkout
OT = "Necropathy-Auto-Battler-/"         # Ossuary Tactics' checkout
FULL = [0, 0, 1080, 1920]                # crop of footage that is already 1080 x 1920


def T(text, y=190, color="white", a=0.0, b=None, size=57, scale=2, font="jersey"):
    """One text block: top at y (px), shown from second a (to second b, else to the shot's end)."""
    d = {"text": text, "font": font, "size": size, "scale": scale, "color": color, "y": y, "from": a}
    if b is not None:
        d["to"] = b
    return d


def end_card(src, ss, crop, logo, subtitle, beats=8, **more):
    """The closing card: dimmed gameplay, the logo, the game's subtitle (None for the main game), where to play."""
    texts = [T("free in your browser", 1040, "white", 0.5, size=38), T("link in bio", 1124, "white", 0.9, size=38)]
    if subtitle:
        texts.insert(0, T(subtitle, 790, "gold", 0.2, size=43, scale=3, font="jacquard"))
    return {"src": src, "ss": ss, "crop": crop, "beats": beats, "dim": 0.66, "texts": texts,
            "logo": {"file": logo, "y": 520, "scale": 3}, **more}


def necropathy():
    """Main game, 140 bpm ("No Heroes Left"): the two long cuts hold 2.4 s shots back to back (clip i starts at i * 2.4 s)."""
    c = lambda i, beats, **k: {"src": MAIN + "build/trailer/necropathy_close.mp4", "ss": i * 2.4 + 0.3, "crop": FULL, "beats": beats, **k}
    w = lambda i, beats, **k: {"src": MAIN + "build/trailer/necropathy_wide.mp4", "ss": i * 2.4 + 0.3, "crop": FULL, "beats": beats, **k}
    hook1, hook2 = T("you don't fight"), T("your horde does", 312, "gold")
    shots = [
        w(0, 4, shade=True, texts=[hook1]),                       # the full horde, minute 18
        w(1, 4, shade=True, texts=[hook1, hook2]),
        c(0, 4, shade=True, texts=[T("45 bosses", 190, "gold", size=57, scale=3)]),  # Seraphine
        c(2, 4),                                                  # Shogun Kurogane
        c(4, 4),                                                  # Moloch
        c(1, 2), c(3, 2),                                         # Zeus, Vargr
        c(5, 4, shade=True, texts=[T("15 acts", 190, "gold", size=57, scale=3)]),    # the T-rexes
        c(7, 4),                                                  # the laser grid (clip 6, the superheroes, is unused: a name tag is drawn mirrored)
        c(9, 4),                                                  # alien beams
        c(8, 4, shade=True, texts=[T("24 summon classes", 190, "white")]),           # hellhounds
        c(10, 4),                                                 # Vhal'Neth
        w(2, 2), w(3, 2),                                         # the Graveyard army, the Reckoning
        end_card(MAIN + "build/trailer/necropathy_wide.mp4", 0.3, FULL, MAIN + "assets/ui/logo.png", None, beats=4),
    ]
    last = dict(shots[-1], ss=2.7, flash=False)                   # the card holds over one more cut of the footage behind it
    last["texts"] = [dict(t, **{"from": 0.0}) for t in last["texts"]]
    shots.append(last)
    return {"root": "/home/user", "bpm": 140, "music": MAIN + "assets/audio/music/liberty_heights.ogg", "music_start": 13.714, "shots": shots}


def ossuary_tactics():
    """Auto battler, 120 bpm ("Six Regiments"): battle-view fights recorded at 2560 x 1440 (2x), 7 s each."""
    f = OT + "build/trailer/"
    band = lambda n, ss: {"src": f + n + ".avi", "ss": ss, "crop": [740, 210, 1080, 640]}           # the clash, both front lines
    close = lambda n, ss, beats, x=1180, **k: {"src": f + n + ".avi", "ss": ss, "crop": [x, 200, 540, 960], "beats": beats, **k}  # 4x on the boss
    shots = [
        close("seraphine", 1.2, 4, shade=True, texts=[T("place your undead"), T("they do the rest", 312, "teal", 0.9)]),
        {"stack": [band("amaterasu", 1.5), band("carmilla", 1.6), band("hades", 1.4)], "beats": 4},
        close("gravejaw", 1.6, 2), close("deus", 1.4, 2),
        {"stack": [band("morningstar", 1.3), band("vhalneth", 1.5), band("greenmother", 1.6)], "beats": 4,
         "texts": [T("15 acts", 860, "gold", 0.0, scale=3), T("45 bosses", 1330, "gold", 0.5, scale=3)]},
        close("greenmother", 2.6, 2), close("vhalneth", 1.5, 2, x=1400),
        {"stack": [band("gravejaw", 2.8), band("deus", 2.6), band("seraphine", 2.6)], "beats": 4, "shade": True, "texts": [T("30 undead classes")]},
        close("amaterasu", 3.2, 2), close("morningstar", 1.3, 2, x=1250),
        end_card(f + "seraphine.avi", 3.6, [1180, 200, 540, 960], OT + "assets/ui/logo.png", "Ossuary Tactics"),
    ]
    return {"root": "/home/user", "bpm": 120, "music": OT + "assets/audio/music/kurogane.ogg", "music_start": 16.0, "shots": shots}


def gravewatch():
    """Tower defense, 132 bpm ("Twilight of the Wolf"): three maps recorded at 3840 x 2160 (3x). The bot plays at x8
    and drops to x1 at movie second 31.1 (Sanctum), 22.8 (Maelstrom), 19.9 (Pandemonium): every "ss" is after that."""
    f = GW + "build/trailer/"
    pan = lambda m, ss, x1, x2, beats=4, **k: {"src": f + m + ".avi", "ss": ss, "crop": [x1, 120, 1080, 1920], "pan": [x2, 120], "beats": beats, **k}  # a 360 x 640 art px window sliding along the road, below the top bar
    fit = lambda m, ss, beats=4, **k: {"src": f + m + ".avi", "ss": ss, "fit": True, "beats": beats, **k}  # the whole map
    shots = [
        fit("sanctum", 33.0, 8, texts=[T("tower defense", 250), T("but every tower", 372, "gold", 1.0), T("is undead", 494, "gold", 1.0)]),
        pan("sanctum", 37.0, 2760, 2200),
        pan("maelstrom", 25.0, 1100, 1700),
        pan("pandemonium", 22.0, 200, 700, shade=True, texts=[T("45 maps", 190, "gold", scale=3)]),
        fit("maelstrom", 30.0),
        pan("sanctum", 41.0, 400, 1100, shade=True, texts=[T("30 towers", 190, "gold", scale=3)]),
        pan("pandemonium", 30.0, 1700, 2300),
        pan("maelstrom", 35.0, 1900, 1400, shade=True, texts=[T("15 acts", 190, "gold", scale=3)]),
        fit("pandemonium", 36.0),
        end_card(f + "sanctum.avi", 42.8, [2400, 120, 1080, 1920], GW + "assets/ui/logo.png", "Gravewatch"),
    ]
    return {"root": "/home/user", "bpm": 132, "music": GW + "assets/audio/music/vigrid.ogg", "music_start": 14.545, "shots": shots}


if __name__ == "__main__":
    for name, fn in (("necropathy", necropathy), ("ossuary_tactics", ossuary_tactics), ("gravewatch", gravewatch)):
        json.dump(fn(), open(os.path.join(HERE, name + ".json"), "w"), indent=1)

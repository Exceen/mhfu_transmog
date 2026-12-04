#!/usr/bin/env python3
"""Build the release package for mod sites (Nexus Mods, GameBanana): dist/transmog_vX_Y.zip with one
text file, a short guide followed by the PPSSPP cheat codes of the In-Game Picker, Per-Set and
Multiplayer Armor / Weapon codes, read from the committed ingame_codes.json and online_codes.json.

Used by .github/workflows/release.yml; can also be run by hand.

Usage: python3 release/make_release.py      (prints the version, e.g. 3.4)
"""
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"

HEADER = """\
## Transmog for MHFU/FUComplete

(c) Exceen

find instructions here: https://exceen.github.io/mhfu_transmog/


QUICK SETUP (PPSSPP):

1. Copy everything from "_S ULJM-05500" to the end into PSP/Cheats/ULJM05500.ini
   You can also open the cheats file in PPSSPP by going to
   ESC Menu -> Cheats -> Edit cheat file (left side)

2. PPSSPP Settings > System > enable "Enable cheats", then start the game
   (or Game > Cheats in the pause menu to toggle single codes).

3. In-game: Item box > Arrange Items > Equipment. Pick up the piece whose
   look you want with O and press Square on the piece that should get it,
   or Triangle to give it to the piece you have equipped.
   Looks are saved on the memory stick, not in your save data.

THIS MOD DOES NOT MODIFY ANYTHING ON YOUR SAVE DATA

Codes:
- In-Game Transmog Picker: the picker itself (required).
- Per-Set Transmog: optional, needs the picker. Every equipment set
  remembers the looks it had when it was registered.
- Multiplayer Armor / Weapon Transmog: other players who also run them
  see your transmog. Players without them just see your real gear.



CHEAT CODES FOR PPSSPP:


_S ULJM-05500
_G Monster Hunter Portable 2nd G [JP]
"""


def main():
    ingame = json.loads((ROOT / "ingame_codes.json").read_text())["cheats"]
    online = json.loads((ROOT / "online_codes.json").read_text())["cheats"]
    cheats = [ingame["picker"], ingame["sets"], online["armor"], online["weapon"]]
    versions = {c["version"] for c in cheats}
    assert len(versions) == 1, f"codes have different versions: {versions}"
    version = versions.pop()

    blocks = [f"_C1 {c['title']}\n" + "\n".join(c["lines"]) for c in cheats]
    text = HEADER + "\n\n".join(blocks) + "\n"

    name = f"transmog_v{version.replace('.', '_')}"
    DIST.mkdir(exist_ok=True)
    (DIST / f"{name}.txt").write_text(text)
    with zipfile.ZipFile(DIST / f"{name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(f"{name}.txt", text)
    print(version)


if __name__ == "__main__":
    main()

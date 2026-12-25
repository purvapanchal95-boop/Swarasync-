"""Renames BitChord to Swarasync in the app's text. Run from the BitChord source folder."""
import glob
import re

# Only the text people read: not resource names, comments or web addresses.
TEXT = re.compile(r'(<(?:string|item)\b[^>]*>)(.*?)(</(?:string|item)>)', re.S)
BRAND = re.compile(r'BitChord(?![A-Za-z]*\.(?:com|in)|/)')

GLASS = {
    "glass_blur": "Glass Blur",
    "glass_tint": "Glass Tint",
    "glass_refraction": "Glass Refraction",
    "glass_refraction_off": "Off while Better Performance for Glass is on",
    "glass_reset": "Reset glass controls",
}

files = []
for pattern in (
    "app/src/main/res/values*/strings.xml",
    "sharedUi/src/commonMain/composeResources/values*/strings.xml",
    "wearos/src/main/res/values*/strings.xml",
):
    files += glob.glob(pattern)
if not files:
    raise SystemExit("No text files found: BitChord has moved them, so rebrand.py needs updating.")

for path in files:
    with open(path, encoding="utf-8") as f:
        text = f.read()
    text = TEXT.sub(lambda m: m.group(1) + BRAND.sub("Swarasync", m.group(2)) + m.group(3), text)
    if path == "app/src/main/res/values/strings.xml":
        add = "".join(
            f'    <string name="{name}">{value}</string>\n'
            for name, value in GLASS.items()
            if f'name="{name}"' not in text
        )
        end = text.rindex("</resources>")
        text = text[:end] + add + text[end:]
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

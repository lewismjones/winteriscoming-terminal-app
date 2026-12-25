#!/usr/bin/env python3
"""Generate macOS Terminal.app profiles (.terminal) for the Winter is Coming themes.

Unofficial port of John Papa's "Winter is Coming" VS Code theme:
https://github.com/johnpapa/vscode-winteriscoming

Usage:
    python3 generate.py            # writes "<theme name>.terminal" for every variant into ./themes/

Only the standard library is needed (plistlib), so it runs on any OS.
Each colour is stored as an NSKeyedArchiver-archived NSColor in the sRGB
colour space, which is how Terminal.app saves colours itself.
"""

import plistlib
from pathlib import Path

# ---------------------------------------------------------------------------
# Variants. Colours come from the theme's `terminal.*` keys in the original
# repo's themes/*.json files. The "No Italics" variants use the same colours.
#
# Selection: the original's terminal.selectionBackground is translucent
# (#4373c240), which Terminal.app can't use, so each variant uses its own
# solid editor.selectionBackground instead.
# ---------------------------------------------------------------------------

# Dark Blue and Dark Black share every ANSI colour; only the background differs.
_DARK_ANSI_BRIGHT = [
    "#5f7e97", "#ef9a9a", "#addb67", "#ffcb6b",
    "#82aaff", "#c792ea", "#7fdbca", "#ffffff",
]
_DARK_ANSI_NORMAL = [  # black (index 0) is set per variant: it equals the background
    "#ef5350", "#22da6e", "#f7ecb5",
    "#219fd5", "#c792ea", "#80cbc4", "#d6deeb",
]

VARIANTS = {
    "dark-blue": {  # themes/WinterIsComing-dark-blue-color-theme.json
        "name": "Winter is Coming (Dark Blue)",
        "background": "#011627",
        "foreground": "#d6deeb",
        "bold": "#d6deeb",
        "cursor": "#219fd5",
        "selection": "#103362",
        # 0-7: black, red, green, yellow, blue, magenta, cyan, white; 8-15: bright
        "ansi": ["#011627", *_DARK_ANSI_NORMAL, *_DARK_ANSI_BRIGHT],
    },
    "dark-black": {  # themes/WinterIsComing-dark-color-theme.json
        "name": "Winter is Coming (Dark Black)",
        "background": "#282822",
        "foreground": "#d6deeb",
        "bold": "#d6deeb",
        "cursor": "#219fd5",
        "selection": "#103362",
        "ansi": ["#282822", *_DARK_ANSI_NORMAL, *_DARK_ANSI_BRIGHT],
    },
    "light": {  # themes/WinterIsComing-light-color-theme.json
        "name": "Winter is Coming (Light)",
        "background": "#ffffff",
        "foreground": "#403f53",
        "bold": "#403f53",
        "cursor": "#219fd5",
        "selection": "#cee1f0",
        "ansi": [
            "#011627", "#de3d3b", "#08916a", "#c5a332",
            "#236ebf", "#7c4dff", "#0097a7", "#7e8993",
            "#403f53", "#f76c6c", "#49d0b0", "#e7c244",
            "#4e8cdf", "#b15a91", "#00bcd4", "#403f53",
        ],
    },
}

# ---------------------------------------------------------------------------
# Extras: original variations inspired by Winter is Coming. They are NOT part
# of John Papa's theme. Written to extras/ instead of themes/.
#
# Where an extra darkens a colour, it keeps the hue and lowers the lightness
# until the colour reaches about 4.5:1 contrast with the background (normal
# colours) or 3:1 (bright colours).
# ---------------------------------------------------------------------------
EXTRAS = {
    "dusk": {
        # Dark Blue's colours on a medium blue.
        "name": "Winter is Coming (Dusk)",
        "background": "#123756",
        "foreground": "#d6deeb",
        "bold": "#d6deeb",
        "cursor": "#219fd5",
        "selection": "#24527d",  # a step lighter than the background
        # black is Dark Blue's navy, so black text stays visible
        "ansi": ["#011627", *_DARK_ANSI_NORMAL, *_DARK_ANSI_BRIGHT],
    },
    "frost": {
        # Light's colours, darkened where needed, on a light blue.
        "name": "Winter is Coming (Frost)",
        "background": "#d0e6f7",
        "foreground": "#403f53",
        "bold": "#403f53",
        "cursor": "#236ebf",
        "selection": "#aacfee",
        "bright_bold": False,  # bold keeps the stronger normal colours
        "ansi": [
            "#011627", "#c32321", "#067253", "#78631e",
            "#2065b0", "#6b36ff", "#00707c", "#5c656e",
            "#78838f",  # bright black: a faded grey (Light uses the text colour)
            "#f43434", "#259077", "#9d7e14",
            "#3f82dc", "#b15a91", "#008fa1", "#403f53",
        ],
    },
    "light-high-contrast": {
        # Light with its readability problems fixed, on white.
        "name": "Winter is Coming (Light High Contrast)",
        "background": "#ffffff",
        "foreground": "#403f53",
        "bold": "#403f53",
        "cursor": "#236ebf",       # Light's #219fd5 is only 3:1 on white
        "selection": "#bcd5ee",    # a little stronger than Light's #cee1f0
        "bright_bold": False,      # bold keeps the stronger normal colours
        "ansi": [
            "#011627", "#dd3432", "#078763", "#8c7424",
            "#236ebf", "#7c4dff", "#008290", "#6d7883",
            "#8a94a0",  # bright black: a faded grey (Light uses the text colour)
            "#f66262", "#2ba789", "#b39017",
            "#4e8cdf", "#b15a91", "#00a3b8", "#403f53",
        ],
    },
}

ANSI_KEYS = [
    "ANSIBlackColor", "ANSIRedColor", "ANSIGreenColor", "ANSIYellowColor",
    "ANSIBlueColor", "ANSIMagentaColor", "ANSICyanColor", "ANSIWhiteColor",
    "ANSIBrightBlackColor", "ANSIBrightRedColor", "ANSIBrightGreenColor",
    "ANSIBrightYellowColor", "ANSIBrightBlueColor", "ANSIBrightMagentaColor",
    "ANSIBrightCyanColor", "ANSIBrightWhiteColor",
]

# NSColorSpace object id for sRGB inside an archived NSColor.
NSCOLORSPACE_SRGB_ID = 7


def hex_to_rgb(value: str) -> tuple[float, float, float]:
    value = value.lstrip("#")
    if len(value) != 6:
        raise ValueError(f"expected #rrggbb, got #{value}")
    return tuple(int(value[i:i + 2], 16) / 255 for i in (0, 2, 4))


def archived_color(hex_value: str) -> bytes:
    """Return a binary plist equivalent to NSKeyedArchiver(NSColor sRGB)."""
    r, g, b = hex_to_rgb(hex_value)
    comps = " ".join(f"{c:.10g}" for c in (r, g, b))
    archive = {
        "$archiver": "NSKeyedArchiver",
        "$version": 100000,
        "$top": {"root": plistlib.UID(1)},
        "$objects": [
            "$null",
            {  # 1: the NSColor
                "$class": plistlib.UID(2),
                "NSColorSpace": 1,
                "NSRGB": comps.encode("ascii") + b"\x00",
                "NSComponents": f"{comps} 1".encode("ascii"),
                "NSCustomColorSpace": plistlib.UID(3),
            },
            {"$classname": "NSColor", "$classes": ["NSColor", "NSObject"]},
            {  # 3: the sRGB colour space
                "$class": plistlib.UID(4),
                "NSID": NSCOLORSPACE_SRGB_ID,
            },
            {"$classname": "NSColorSpace", "$classes": ["NSColorSpace", "NSObject"]},
        ],
    }
    return plistlib.dumps(archive, fmt=plistlib.FMT_BINARY)


def build_profile(variant: dict) -> dict:
    profile = {
        "name": variant["name"],
        "type": "Window Settings",
        "ProfileCurrentVersion": 2.07,
        # VS Code draws bold text in bright colours by default
        # (terminal.integrated.drawBoldTextInBrightColors), so match it.
        # An extra can turn it off with "bright_bold": False.
        "UseBrightBold": variant.get("bright_bold", True),
        # Terminal's "Dynamic foreground colors" adjusts ANSI text colours on
        # screen, so the theme's exact values would not show. Turn it off.
        "DynamicANSIForegroundColors": False,
        "BackgroundColor": archived_color(variant["background"]),
        "TextColor": archived_color(variant["foreground"]),
        "TextBoldColor": archived_color(variant["bold"]),
        "CursorColor": archived_color(variant["cursor"]),
        "SelectionColor": archived_color(variant["selection"]),
    }
    if len(variant["ansi"]) != 16:
        raise ValueError(f"{variant['name']}: need 16 ANSI colours")
    for key, value in zip(ANSI_KEYS, variant["ansi"]):
        profile[key] = archived_color(value)
    return profile


def write_profiles(variants: dict, folder: str) -> None:
    root = Path(__file__).resolve().parent
    out_dir = root / folder
    out_dir.mkdir(exist_ok=True)
    for variant in variants.values():
        # Terminal.app names an imported profile after the file, so the file
        # name must be the theme's display name, e.g. "Winter is Coming (Dark Blue)".
        path = out_dir / f"{variant['name']}.terminal"
        with path.open("wb") as fh:
            plistlib.dump(build_profile(variant), fh, fmt=plistlib.FMT_XML, sort_keys=True)
        print(f"wrote {path.relative_to(root)}")


def main() -> None:
    write_profiles(VARIANTS, "themes")
    write_profiles(EXTRAS, "extras")


if __name__ == "__main__":
    main()

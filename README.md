# Winter is Coming for Terminal.app

An **unofficial** port of John Papa's [Winter is Coming](https://github.com/johnpapa/vscode-winteriscoming) VS Code theme to the macOS Terminal app.

![Winter is Coming (Dark Blue) in Terminal.app](screenshots/dark-blue.png)

## Variants

All three colour variants of the original theme are included:

| Variant | File |
|---|---|
| Dark Blue | [`Winter is Coming (Dark Blue).terminal`](themes/) |
| Dark Black | [`Winter is Coming (Dark Black).terminal`](themes/) |
| Light | [`Winter is Coming (Light).terminal`](themes/) |

The original's "No Italics" variants use the same colours as their regular versions, so they don't need separate profiles.

## Install

1. Download the zip from the [latest release](https://github.com/lewismjones/winteriscoming-terminal-app/releases/latest) and unzip it. It contains all three variants.

   You can also download a single variant from the [`themes`](themes/) folder: open the file on GitHub and click **Download raw file**.
2. Import the variant you want in either of these ways:
   - Double-click the file, or
   - In Terminal, open **Settings → Profiles**, click the **⋯** button under the profile list, and choose **Import…**.
3. Select the imported profile, e.g. **Winter is Coming (Dark Blue)**, and click **Default** to use it for new windows.

To update to a newer version, delete the old profile first (select it and click **–**), then import the new file. Importing again without deleting adds a second copy.

## What the profiles set

- **Colours:** background, text, bold text, cursor, selection and the 16 ANSI colours
- **Use bright colors for bold text:** on, which matches how VS Code's terminal draws bold text
- **Dynamic foreground colors:** off, so text shows the theme's exact colours

Everything else, including the font, font size and window size, uses Terminal's defaults. Set them after importing.

## Colours

The colours come from the `terminal.*` keys in the original theme's files in
[`themes/`](https://github.com/johnpapa/vscode-winteriscoming/tree/main/themes).

### Dark Blue and Dark Black

The two dark variants share every colour except the background.

| Role | Normal | Bright |
|---|---|---|
| Background | `#011627` (Dark Blue), `#282822` (Dark Black) | |
| Text / bold text | `#d6deeb` | |
| Cursor | `#219fd5` | |
| Selection | `#103362` | |
| Black | same as the background | `#5f7e97` |
| Red | `#ef5350` | `#ef9a9a` |
| Green | `#22da6e` | `#addb67` |
| Yellow | `#f7ecb5` | `#ffcb6b` |
| Blue | `#219fd5` | `#82aaff` |
| Magenta | `#c792ea` | `#c792ea` |
| Cyan | `#80cbc4` | `#7fdbca` |
| White | `#d6deeb` | `#ffffff` |

### Light

| Role | Normal | Bright |
|---|---|---|
| Background | `#ffffff` | |
| Text / bold text | `#403f53` | |
| Cursor | `#219fd5` | |
| Selection | `#cee1f0` | |
| Black | `#011627` | `#403f53` |
| Red | `#de3d3b` | `#f76c6c` |
| Green | `#08916a` | `#49d0b0` |
| Yellow | `#c5a332` | `#e7c244` |
| Blue | `#236ebf` | `#4e8cdf` |
| Magenta | `#7c4dff` | `#b15a91` |
| Cyan | `#0097a7` | `#00bcd4` |
| White | `#7e8993` | `#403f53` |

### Notes

- **Selection:** the original's terminal selection colour is translucent (`#4373c240`), which Terminal.app can't use. Each profile uses the theme's own solid editor selection colour instead.
- **Black:** in the dark variants, ANSI black is the same as the background, as in the original, so text drawn in black is invisible.
- **Light and bold text:** some of Light's bright colours (yellow, green, cyan) are pale on white. Because bold text uses the bright colours, bold text in those colours can be hard to read. VS Code partly hides this with its minimum-contrast setting; Terminal has no equivalent. If it bothers you, turn off **Use bright colors for bold text** in the profile's Text settings.
- Colours are stored in the sRGB colour space, so they match VS Code on screen.

## Extras

The [`extras`](extras/) folder has three original variations. They're inspired by Winter is Coming but **not part of John Papa's theme**, so they aren't in the releases. Download them from the folder (open the file on GitHub and click **Download raw file**).

| Extra | What it is |
|---|---|
| **Dusk** | Dark Blue's colours on a medium blue (`#123756`), with a lighter selection (`#24527d`) and black kept as Dark Blue's navy so black text stays visible. |
| **Frost** | Light's colours on a light blue (`#d0e6f7`). Colours that would be hard to read on blue are darkened, keeping their hue. |
| **Light High Contrast** | Light on white with its readability problems fixed (details below). |

Frost and Light High Contrast also make these changes to Light:

- **Pale colours darkened:** normal colours to at least 4.5:1 contrast with the background and bright colours to at least 3:1, keeping each colour's hue. Yellow changes the most, becoming a darker gold.
- **Faded text:** Light's bright black is the same as its text colour, so text meant to look faded (comments, hints, shell autosuggestions) looks normal. These use a grey instead.
- **Use bright colors for bold text** is off, so bold text keeps the stronger normal colours instead of the paler bright ones.
- **Cursor** is a darker blue (`#236ebf`) that stands out on a light background, and the **selection** is a little stronger.

The exact colours of every extra are in [`generate.py`](generate.py).

## Building

The `.terminal` files are generated by [`generate.py`](generate.py), which needs only Python 3 and its standard library:

```sh
python3 generate.py
```

It writes the faithful variants to `themes/` and the extras to `extras/`. Each colour in a `.terminal` file is an archived `NSColor`, so edit the colours in `generate.py` rather than in the generated files. To add a variant, add an entry to `VARIANTS` (or `EXTRAS`) in the script.

## Credits

- **Theme and colours:** [John Papa](https://github.com/johnpapa), [Winter is Coming for VS Code](https://github.com/johnpapa/vscode-winteriscoming)
- **Terminal.app port:** Lewis Jones

This project is not affiliated with or endorsed by John Papa.

## License

[MIT](LICENSE). The original theme is MIT licensed, `Copyright (c) 2015-2017 JohnPapa.net, LLC`.

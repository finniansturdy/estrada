# Estrada

An all-capitals display typeface drawn from a Portuguese tiled road sign. *Estrada* means "road".

## Axes

| Axis | Tag | Range | Default |
|---|---|---|---|
| Weight | `wght` | 300 (Light) to 700 (Bold) | 400 |
| Crossbar | `XBAR` | -100 (low) to +100 (high) | 0 |
| Width | `wdth` | 75 (narrow) to 125 (wide) | 100 |

Crossbar also moves the bar or waist of the figures 3, 4 and 8, including their small versions.

Width only changes the straight-sided capitals E F H K L N T Z (with their alternates, narrow forms, accented E and the ETX ligature), plus `?` `¿` `‽` and the arrows. Round letters (B D G J P R U) stay the same width at every setting. Æ and Œ have their own outlines so they don't follow E; apply E edits to them by hand.

The source has 27 masters (3 weights × 3 crossbar positions × 3 widths) and they must stay compatible. The Light, Regular and Bold OTFs are at width 100.

## OpenType features

| Tag | Name | What it does |
|---|---|---|
| `ss01` | Round S | S built from the 8 |
| `ss02` | Squished G | G built from the 5 |
| `ss03` | Diagonal N | N with the full diagonal |
| `ss09` | Diagonal M | M with diagonal strokes |
| `ss10` | Diagonal W | W with diagonal strokes |
| `ss11` | Diagonal N, M and W | All three diagonals at once |
| `ss04` | Narrow repeats | Narrower letters for repeats within a word (A E L M N O R S T) |
| `ss07` | Long-footed E | E with a longer bottom arm |
| `ss05` | Flagged 1 | 1 with a flag |
| `ss06` | Small decimals | Small figures after a comma or point, as in `268,4K.` |
| `tnum` | Tabular figures | Equal-width figures |
| `ss08` | Straight arrows | Straight arrows in place of the default squiggle ones |
| `calt` | Squiggle arrows | `~>` `<~` `<~>` become squiggle arrows |
| `calt` | Typed straight arrows | `->` `<-` `<->` become straight arrows |
| `calt` | Diagonal arrows | `/>` `\>` `</` `<\` become ↗ ↘ ↙ ↖ |
| `calt` | Centred colon | Colon centred on the caps next to a letter or figure, as in `12:30` |
| `liga` | ETX ligature | ETX joins into one sign |
| `locl` | Turkish i | In Turkish, Azerbaijani and Crimean Tatar text, i becomes İ |

`calt`, `liga`, `locl`, `kern` and `mark` are on by default. Accents are placed with anchors, so text typed with combining accents positions them correctly too.

## Files

- `Estrada.glyphs`: the editable source (Glyphs 4). Make all changes here.
- `fonts/otf`: Light, Regular and Bold
- `fonts/variable`: the variable TTF
- `fonts/web`: WOFF2 conversions

The files in `fonts/` are exports. Re-export them after changing the source.

## Working on it

1. `git pull`
2. Open `Estrada.glyphs`, edit and save.
3. Export into `fonts/`.
4. Commit and push.

Avoid editing the source on two branches or machines at once, as merge conflicts in a font file are hard to resolve.

## Licence

Estrada is licensed under the [SIL Open Font License 1.1](OFL.txt). You can use, modify and redistribute it freely, including commercially, but you can't sell the font files on their own.

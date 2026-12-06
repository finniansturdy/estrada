# Estrada

An all-capitals display typeface drawn from a Portuguese tiled road sign. *Estrada* means "road".

## Axes

| Axis | Tag | Range | Default |
|---|---|---|---|
| Weight | `wght` | 300 (Light) to 700 (Bold) | 400 |
| Crossbar | `XBAR` | -100 (low) to +100 (high) | 0 |
| Width | `wdth` | 75 (narrow) to 125 (wide) | 100 |

Crossbar also moves the bar or waist of the figures 3, 4 and 8, including their small versions.

Width only changes E, F, H and `?`, plus the glyphs built on them (accented E, the narrow E, `¿` and the combined marks). Everything else stays the same. Æ and Œ have their own outlines so they don't follow E; apply E edits to them by hand.

The source has 27 masters (3 weights × 3 crossbar positions × 3 widths) and they must stay compatible. The Light, Regular and Bold OTFs are at width 100.

## OpenType features

| Tag | What it does |
|---|---|
| `ss01`, `tnum` | Tabular figures |
| `ss02` | 1 with a flag |
| `ss04` | Small figures after a comma or point, as in `268,4K.` |
| `ss06` | Round S built from the 8 |
| `ss07` | Round G built from the 5 |
| `ss08` | Original N with the full diagonal |
| `calt` (on by default) | Colon centred on the caps when it sits next to a letter or figure, as in `12:30` and `NOTE:` |
| `calt` (typed arrows) | `->` `-->` `<-` `<--` `<->` `=>` `<=>` become arrows, only when written between spaces |
| `ss05` | Narrower letters for repeats within a word (A E L M N O R S T) |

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

No licence has been chosen yet.

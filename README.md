# Estrada

An all-capitals display typeface drawn from a Portuguese tiled road sign. *Estrada* means "road".

## Axes

| Axis | Tag | Range | Default |
|---|---|---|---|
| Weight | `wght` | 300 (Light) to 700 (Bold) | 400 |
| Crossbar | `XBAR` | -100 (low) to +100 (high) | 0 |

## OpenType features

| Tag | What it does |
|---|---|
| `ss01`, `tnum` | Tabular figures |
| `ss02` | 1 with a flag |
| `ss03` | Pointed double-V W |
| `ss04` | Small figures after a comma or point, as in `268,4K.` |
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

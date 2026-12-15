# Estrada

![Estrada](documentation/estrada-tile.png)

Estrada takes its name from the Portuguese word for road, and its form from the tiled distance signs on Portugal's Casas dos Cantoneiros, the houses where road workers once lived. The lettering varied from one house to the next. Estrada lets you explore those differences by adjusting the weight and width of the letters and the height of their crossbars. Even the small decimal figures used to mark distances have found their way into the typeface.

Specimen and download: <https://estradafont.com>

| | |
|---|---|
| Design | Finnian Sturdy |
| Style | Capitals only, display |
| Axes | Weight 300–700, Crossbar (`CRSB`) −100–100, Width 75–125 |
| Glyphs | 467 |
| Languages | Latin, Western European |
| Version | 1.000 |
| Licence | SIL Open Font License 1.1 |

Lowercase letters map to the capitals.

## Axes

| Axis | Tag | Range | Default |
|---|---|---|---|
| Weight | `wght` | 300–700 | 400 |
| Crossbar (waist) | `CRSB` | −100–100 | 0 |
| Width | `wdth` | 75–125 | 100 |

Crossbar raises (positive) or lowers (negative) the crossbars of A B E F G H K M N P R W Y and the bar or waist of 4 and 8. The default 3 does not move; the round-top 3 (`ss12`) does.

Width changes only the straight-sided capitals (E F H L N T Z), `?` and the arrows. Round letters and K keep the same width.

## Features

| Tag | What it does |
|---|---|
| `ss01` | Round S |
| `ss02` | Squished G |
| `ss03` | Diagonal N |
| `ss09` / `ss10` / `ss11` | Diagonal M / W / N, M and W |
| `ss04` | Narrow repeats |
| `ss05` | Flagged 1 |
| `ss06` | Small decimals after a comma or point, as in `268,4K.` |
| `ss07` | Long-footed E |
| `ss08` | Straight arrows |
| `ss12` | Round-top 3 |
| `tnum` | Tabular figures |
| `calt` | Arrows from `->` `<-` `~>` `<~` `/>` `\>`, centred colon in times |
| `liga` | ETX ligature |

## Web

```css
@font-face {
  font-family: "Estrada";
  src: url("Estrada-VariableVF.woff2") format("woff2");
  font-weight: 300 700;
  font-stretch: 75% 125%;
}

.sign {
  font-family: "Estrada", sans-serif;
  font-weight: 600;
  font-stretch: 110%;
  font-variation-settings: "CRSB" 40;
  font-feature-settings: "ss06" 1;
}
```

## Building

The source is `Estrada.glyphs`, saved from Glyphs 4. `gftools-builder` can't read Glyphs 4 files yet (glyphsLib 6.17 fails on them), so `config.yaml` is kept for when it can and the font is built by hand:

1. Export the variable font from Glyphs 4 (TTF, no overlap removal, production names).
2. Run `python3 scripts/postprocess_vf.py <input.ttf> <output.ttf>`. It needs `fonttools` and `gftools`, and it makes the font meet the Google Fonts spec without changing the drawing.

## Licence

[SIL Open Font License 1.1](OFL.txt). Copyright 2026 The Estrada Project Authors.

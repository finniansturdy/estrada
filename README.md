# Estrada

![Estrada](documentation/estrada-tile.png)

An all-capitals display typeface drawn from a Portuguese tiled road sign. *Estrada* means "road".

**Specimen and download: <https://estradafont.com>**

Font files are also in this repo: [variable TTF](fonts/variable), [static OTFs](fonts/otf) and [WOFF2](fonts/web). Lowercase letters map to the capitals, so type in any case.

![The Estrada specimen: three Portuguese places with their distances, set like a tiled road sign](documentation/specimen-hero.jpg)

## About

Portugal's Casas dos Cantoneiros, the old roadmenders' houses, sit right on the edge of some of the earliest roads up and down the country. On their side walls, fading distance signs carry distinctive lettering, with each cantoneiro's signs slightly different to the next.

Estrada pays tribute to them: a variable typeface drawing on that forgotten lettering to bring it into the modern day. Adjust the weight, width and waist to give the type your own feel, and lean into features like alternate characters, contextual options, arrows and symbols. The signs set their distances with a small decimal and a small K (`5,5 K.`), and the figures here do the same.

![Tiled signs and roadmenders' houses that Estrada is drawn from](documentation/specimen-introduction.jpg)

| | |
|---|---|
| Design | Finnian Sturdy |
| Style | Capitals only, display (Neo Deco, a modern take on Art Deco) |
| Axes | Weight 300 to 700 · Waist (`CRSB`) −100 to 100 · Width 75 to 125 |
| Glyphs | 465 |
| Languages | Latin, Western European |
| Formats | Variable TTF, OTF, WOFF2 |
| Licence | SIL Open Font License 1.1 |
| Version | 1.000 |
| Released | 30 Nov 2026 |

## Weights

Light (300), Regular (400) and Bold (700), with every weight in between.

![Light, Regular and Bold](documentation/specimen-weights.jpg)

## Axes

| Axis | Tag | Range | Default |
|---|---|---|---|
| Weight | `wght` | 300 (Light) to 700 (Bold) | 400 |
| Crossbar (waist) | `CRSB` | -100 (low) to +100 (high) | 0 |
| Width | `wdth` | 75 (narrow) to 125 (wide) | 100 |

Crossbar also moves the bar or waist of the figures 3, 4 and 8, including their small versions. K varies with Crossbar only.

Width only changes the straight-sided capitals E F H L N T Z (with their alternates, narrow forms, accented E and the ETX ligature), plus `?` `¿` `‽` and the arrows. Round letters (B D G J P R U) and K stay the same width at every setting. Æ and Œ have their own outlines so they don't follow E; apply E edits to them by hand.

The source has 27 masters (3 weights × 3 crossbar positions × 3 widths) and they must stay compatible. The Light, Regular and Bold OTFs are at width 100.

![The waist and width axes](documentation/specimen-waist-width.jpg)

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
| `ss12` | Round-top 3 | 3 with a round top. The default 3 is flat-topped |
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

![Every stylistic set, figure feature and arrow](documentation/specimen-features.jpg)

## Glyphs

465 glyphs: 26 capitals, 108 accented letters, figures and fractions, punctuation, currency, math signs and arrows. Lowercase letters map to the capitals.

![The glyph set](documentation/specimen-glyphs.jpg)

## In use

![Estrada on a café window and a van](documentation/specimen-samples.jpg)

## Using it on the web

```css
@font-face {
  font-family: "Estrada";
  src: url("Estrada-VariableVF.woff2") format("woff2");
  font-weight: 300 700;
  font-stretch: 75% 125%;
}

.sign {
  font-family: "Estrada", sans-serif;
  font-weight: 600;                     /* wght */
  font-stretch: 110%;                   /* wdth */
  font-variation-settings: "CRSB" 40;   /* waist */
  font-feature-settings: "ss06" 1;      /* small decimals */
}
```

## Files

- `Estrada.glyphs`: the editable source (Glyphs 4). Make all changes here.
- `fonts/otf`: Light, Regular and Bold
- `fonts/variable`: the variable TTF, named `Estrada[CRSB,wdth,wght].ttf` as Google Fonts requires
- `fonts/web`: WOFF2 conversions
- `documentation/`: the tile visual and the specimen images used in this README
- `scripts/postprocess_vf.py`: run on the variable TTF after every export (see below)
- `googlefonts/`: `METADATA.pb`, description and article for a Google Fonts submission
- `config.yaml`: `gftools-builder` config (not usable until glyphsLib reads Glyphs 4 files)
- `OFL.txt`, `AUTHORS.txt`, `CONTRIBUTORS.txt`: licence and credits

The files in `fonts/` are exports. Re-export them after changing the source.

The specimen site ([estrada-specimen](https://github.com/finniansturdy/estrada-specimen)) takes its font from the variable TTF here: its `update-font.py` rebuilds the web font and the download zip from that file.

## Working on it

1. `git pull`
2. Open `Estrada.glyphs`, edit and save.
3. Export into `fonts/`, then run `python3 scripts/postprocess_vf.py "fonts/variable/Estrada[CRSB,wdth,wght].ttf" "fonts/variable/Estrada[CRSB,wdth,wght].ttf"`. It flattens nested components and adds HVAR, `gasp`, the Google Fonts instances, names and `meta` table, and needs `pip install gftools`. Then re-save the WOFF2.
4. Commit and push.

Avoid editing the source on two branches or machines at once, as merge conflicts in a font file are hard to resolve.

## Latest updates

**13 Dec 2026**
- The default 3 is now flat-topped, with its bowl overshooting the top bar like the 5's. The round-top 3 moves to `ss12`.
- Small figures rebuilt from the big digits at 61%, and heavier at Light.
- The lightest masters moved halfway to Regular, with thinner A, P and R. The outer joins of R and P are eased at Light. Digit kerning tightened.

**12 Dec 2026**
- K no longer changes width with the Width axis; it varies with Crossbar only.
- 18 accented composites added. ETX has a lower middle arm on its E. Arrowheads on the diagonal arrows are sharper, and the squiggle arrows use the tilde wave. The copyright and registered signs match the inner letter stroke.
- Math-sign widths equalised, outline fixes from an audit, and a variable font flattened and post-processed for Google Fonts.

**11 Dec 2026**
- The Crossbar axis tag is renamed from `XBAR` to `CRSB`.
- Smoother squiggles with flat vertical ends on `~`, the tilde accent and the squiggle arrows. Cedilla and ogonek redrawn from the small 5's bowl.

**10 Dec 2026**
- Width axis for the straight-sided capitals, with the round letters held fixed. ETX ligature, typed `->` and `~>` arrows, diagonal M and W, and the OFL licence added.

## Licence

Estrada is free and open source, licensed under the [SIL Open Font License, Version 1.1](OFL.txt). Copyright 2026 The Estrada Project Authors, designed by Finnian Sturdy. Project site: <https://estradafont.com>.

In short, you can:

- use Estrada for anything, including commercial work, print, web, apps and logos
- embed it in documents and software
- study it, change it and share your changes, as long as modified versions are also released under the OFL

You can't:

- sell the font files on their own
- use a Reserved Font Name for a modified version. `OFL.txt` currently declares none, so no name is reserved.

The full text is in [OFL.txt](OFL.txt); the official FAQ is at <https://openfontlicense.org>. This summary is not legal advice.

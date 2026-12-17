# Add CRSB (Crossbar) axis

Adds a new custom axis, `CRSB` (Crossbar), to the Axis Registry, in support of onboarding **Estrada** to Google Fonts.

## Axis

| | |
|---|---|
| Tag | `CRSB` |
| Display name | Crossbar |
| Range | −100 to 100 |
| Default | 0 |
| Precision | 0 |
| Fallback | Default = 0 |

## What it does

Estrada is an all-capitals display typeface drawn from the tiled distance signs on Portuguese road-worker houses (Casas dos Cantoneiros), where the lettering varied from sign to sign. `CRSB` moves the crossbars of letters (A, B, E, F, G, H, P, R and others) and the bar or waist of figures such as 3, 4 and 8, which reproduces that variation. Negative values lower the crossbars, positive values raise them. Advance widths do not change, so the axis can be animated without reflowing text.

## Why a registry entry rather than a private axis

The axis is not covered by any existing registered axis: `wght`, `wdth` and `opsz` do not move internal horizontal strokes, and `GRAD`, `XTRA`, `YOPQ` and similar parametric axes do not either. The tag is uppercase, as required for custom axes.

## Font

- Source: https://github.com/finniansturdy/estrada
- Project site: https://estradafont.com
- Variable font axes: `wght` 300–700, `CRSB` −100–100, `wdth` 75–125

## Checklist

- [ ] `Lib/axisregistry/data/crossbar.textproto` added
- [ ] Illustration SVG added if the maintainers want one (not included in this draft)
- [ ] Tests pass locally

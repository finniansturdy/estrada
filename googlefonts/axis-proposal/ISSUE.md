# Axis Proposal: CRSB (Crossbar)

Axis Registry issue: https://github.com/googlefonts/axisregistry/issues/225

Proposed for **Estrada** (https://github.com/finniansturdy/estrada), an all-capitals display family being onboarded to Google Fonts.

## Axis

| | |
|---|---|
| Tag | `CRSB` |
| Display name | Crossbar |
| Range | −100 to 100 |
| Default | 0 |
| Precision | 0 |
| Fallback | `Default` = 0 |
| `fallback_only` | false |

Description: *Moves the crossbars of letters such as A, E, F, H and R, and the bar or waist of figures 4 and 8. Negative values lower them and positive values raise them, without changing the glyph's overall height or width.*

## Check against the registry (protocol step 1)

No registered axis covers this. `wght`, `wdth`, `GRAD`, `ROND`, `SHRP`, `XTRA`, `XOPQ`, `YOPQ` and the other `X…`/`Y…` parametric axes change stroke thickness, shape or element size, not the vertical position of a crossbar. Estrada's signage letterforms vary exactly where the bar sits, so this is a design axis in its own right and could be reused by other lettering and signage-style families.

## Behaviour

In Estrada's default master the bar of H sits at y = 350 (cap height 700). At `CRSB` −100 it sits at 210 and at +100 it sits at 460. Letters with crossbars (A B E F G H K M N P R W Y) and the figures 4 and 8 move together.

## Illustration

An SVG (`crossbar.svg`) showing H, A and 4 at −100, 0 and 100 goes in with the pull request.

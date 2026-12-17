# Add Estrada to Google Fonts

Title: `Estrada: new family (variable, wght + wdth + CRSB)`

## Family

| | |
|---|---|
| Name | Estrada |
| Designer | Finnian Sturdy |
| Category | Display (sans serif) |
| Licence | SIL OFL 1.1 |
| Version | 1.000 |
| Scripts | Latin (`latin`, `latin-ext`) |
| Specimen | https://estradafont.com |
| Source repository | https://github.com/finniansturdy/estrada |
| Source file | `Estrada.glyphs` (Glyphs 4), built with `config.yaml` |

## About

Estrada takes its name from the Portuguese word for road, and its form from the tiled distance signs on Portugal's Casas dos Cantoneiros, the houses where road workers once lived. The lettering varied from one house to the next. Estrada lets you explore those differences by adjusting the weight and width of the letters and the height of their crossbars. It is a capitals-only display face; lowercase letters map to the capitals. Even the small decimal figures used to mark distances have found their way into the typeface (`ss06`).

## Axes

| Axis | Tag | Range | Default | Registry |
|---|---|---|---|---|
| Weight | `wght` | 300–700 | 400 | registered |
| Width | `wdth` | 75–125 | 100 | registered |
| Crossbar | `CRSB` | −100–100 | 0 | **proposed**: https://github.com/googlefonts/axisregistry/issues/225 |

`CRSB` is not yet in the Axis Registry. The proposal is open at the link above (no review comments yet). Please treat that issue as a dependency of this request; I'm happy to adjust the axis metadata if reviewers ask.

## Files in this request

- `fonts/variable/Estrada[CRSB,wdth,wght].ttf` (variable, post-processed with `scripts/postprocess_vf.py`)
- `googlefonts/METADATA.pb`
- `googlefonts/article/ARTICLE.en_us.html` with specimen images
- `OFL.txt`, `AUTHORS.txt`, `CONTRIBUTORS.txt`

## QA

Fontbakery `check-googlefonts` on the variable font: 135 PASS, 5 WARN, 0 FAIL, 0 ERROR. `check-opentype`: 0 FAIL, 0 WARN.

Remaining warnings, none blocking:
- `CRSB` not in the registry (see above).
- `STUR` vendor ID not yet recognised.
- `outline_alignment_miss` flags points at y = −0.5 on J, j, IJ, ij and related glyphs. These are implied on-curve points between two off-curve points in the TrueType quadratic outline, not drawn nodes.
- Some combining and modifier marks (U+02D8, U+02D9, U+02DB, U+0302, U+0306, U+0307) are not reachable through the declared subsets.
- Optional `GF_Phonetics_SinoExt` auxiliary characters (ſ, ʻ) are missing.

## Notes for reviewers

- Named instances: Light, Regular, Medium, SemiBold, Bold, all at `CRSB` 0 and `wdth` 100.
- The `CRSB` axis is documented with an animated demonstration in `googlefonts/axis-proposal`.

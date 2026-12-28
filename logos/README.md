# Logos

Every logo drafted for this profile and for the repositories, so that none is lost. All share one style: a cream rounded square, black ink and one red accent, like the Shinsa and DeckTeX app icons.

## In use

| Logo | File | Used for |
|---|---|---|
| <img src="svg/t1e-seal-indigo.svg" width="48"> | `svg/t1e-seal-indigo.svg` | Personal logo and avatar (CB seal, indigo) |
| <img src="svg/m7-matrix-curve.svg" width="48"> | `svg/m7-matrix-curve.svg` | MVST-Matlab |
| <img src="svg/c5-hybrid.svg" width="48"> | `svg/c5-hybrid.svg` | HybridSystemsToolbox |
| <img src="svg/m6-pareto.svg" width="48"> | `svg/m6-pareto.svg` | codesign-mcdp |
| <img src="svg/c8-interaction.svg" width="48"> | `svg/c8-interaction.svg` | CRNToolkit |
| <img src="svg/c3-reaction.svg" width="48"> | `svg/c3-reaction.svg` | EECI (antithetic integral controller) |
| <img src="svg/m5-polytope.svg" width="48"> | `svg/m5-polytope.svg` | sosnosdp |

## Kept for later

| Logo | File | Planned for |
|---|---|---|
| <img src="svg/c7-multilayer.svg" width="48"> | `svg/c7-multilayer.svg` | The complex-systems framework, once published |

All the other drafts are in `svg/`, and the comparison sheets in `sheets/`: C = complex systems, M = maths, T = making tools, T1… = the seal colours.

## Remaking them

`make.py` draws every logo (Python 3 with NumPy and fontTools):

```
LOGO_FONT=/path/to/NotoSerifJP.ttf python3 make.py out
```

The font is only needed for the CB seals; their letters are stored as outlines in the SVG files, so the files themselves need no font.

## Credits

The letters of the CB seals are glyphs from [Noto Serif JP](https://github.com/google/fonts), under the SIL Open Font License 1.1.

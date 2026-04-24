# mnras_style

`mnras_style` is a small helper package for making Matplotlib figures fit naturally into an MNRAS paper.

It handles the two parts that usually matter most:

- matching the MNRAS TeX font setup in Matplotlib
- sizing figures from the actual TeX layout, instead of guessing widths by eye

In practice, the package gives you:

- a bundled Matplotlib style file for the MNRAS-like TeX/font setup
- a `TexDimensions` helper that reads `\columnwidth`, `\textwidth`, and `\textheight` from a TeX log

## Installation

Install the package from the repository root:

```bash
pip install -e .
```

The style enables `text.usetex`, so you also need a working LaTeX installation with the packages used in the preamble, including `newtxtext`, `newtxmath`, `siunitx`, and `amsmath`.

## Quick Start

If you already have a paper TeX file and its compiled `.log`, the usual workflow looks like this:

```python
import matplotlib.pyplot as plt

from mnras_style import TexDimensions

plt.style.use("mnras_style.mnras")

dims = TexDimensions("paper.tex")
fig = plt.figure(figsize=(dims.COLUMNWIDTH_IN, 3.0))
```

That gives you:

- the bundled MNRAS-oriented font and TeX setup
- figure dimensions based on the compiled paper layout

If you just want the historical default MNRAS dimensions, use `TexDimensions()` with no argument.

## What `TexDimensions` Does

`TexDimensions` stores dimensions in native TeX points and provides inch-converted properties for Matplotlib.

Available attributes:

- `COLUMNWIDTH`, `TEXTWIDTH`, `TEXTHEIGHT` for raw TeX-point values
- `COLUMNWIDTH_IN`, `TEXTWIDTH_IN`, `TEXTHEIGHT_IN` for inches

Behavior:

- `TexDimensions()` uses the older MNRAS defaults: `240pt`, `504pt`, and `682pt`
- `TexDimensions("paper.tex")` reads the matching `paper.log`
- if the log file is missing, it raises an error telling you to compile the TeX file first
- if the tagged dimensions are missing from the log, it raises an error showing the `\typeout{...}` lines to add

Example:

```python
from mnras_style import TexDimensions

dims = TexDimensions("paper.tex")
print(dims)
print(dims.COLUMNWIDTH_IN)
```

## Getting Dimensions From Your Paper

`TexDimensions("paper.tex")` expects the TeX log to contain tagged lines like:

```tex
\typeout{COLUMNWIDTH=\the\columnwidth}
\typeout{TEXTWIDTH=\the\textwidth}
\typeout{TEXTHEIGHT=\the\textheight}
```

This repository includes [mnras.tex](mnras.tex), a minimal probe document that writes those values to the log and also prints them in the PDF.

TeX dimensions are reported in TeX points, so convert to inches with:

```text
inches = pt / 72.27
```

## Notes On MNRAS Defaults

The package defaults to the older `240pt` / `504pt` / `682pt` layout when no TeX file is supplied.

The probe document in this repository reports the dimensions from the currently installed `mnras` class. With the version used while preparing this package (`v3.2`, `2023/07/20`), those values are `244pt`, `508pt`, and `682pt`.

So the package supports two reasonable modes:

- use `TexDimensions()` if you want a stable fallback
- use `TexDimensions("paper.tex")` if you want the dimensions from the actual class version your paper was compiled with

## Bundled Style Details

The bundled Matplotlib style enables:

- `text.usetex: True`
- `newtxtext` and `newtxmath`
- `siunitx` and `amsmath`
- serif fonts consistent with the stock MNRAS template
- `font.size: 8.0`, chosen to match figure-caption scale rather than 9pt body text
- `figure.dpi: 600`

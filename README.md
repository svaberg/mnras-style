# mnras_style

Tiny Matplotlib setup for figures that can be dropped straight into a TeX paper.

It gives you:

- `plt.style.use("mnras_style.mnras")` for the bundled TeX/font setup
- `DEFAULT_COLUMNWIDTH`, `DEFAULT_TEXTWIDTH`, and `DEFAULT_TEXTHEIGHT` in TeX points
- `TexDimensions("paper.tex")` for the actual dimensions from `paper.log`

Install it locally with:

```bash
pip install -e /Users/dagfev/Documents/starwinds/mnras-style
```

Basic usage:

```python
import matplotlib.pyplot as plt

from mnras_style import TexDimensions

plt.style.use("mnras_style.mnras")

dims = TexDimensions("../paper.tex")
fig = plt.figure(figsize=(dims.COLUMNWIDTH_IN, 3.0))
```

Dimensions:

- The module defaults are the older `240pt` / `504pt` / `682pt` layout in native TeX points.
- `TexDimensions()` gives those defaults.
- `TexDimensions("paper.tex")` reads `paper.log`.
- `TexDimensions` stores the native values as `COLUMNWIDTH`, `TEXTWIDTH`, and `TEXTHEIGHT`.
- Use `COLUMNWIDTH_IN`, `TEXTWIDTH_IN`, and `TEXTHEIGHT_IN` when you actually want inches for Matplotlib.
- If the log file does not contain the tagged values, the class tells you which `\typeout{...}` lines to add.
- For dimensions from the actual paper:

```python
from mnras_style import TexDimensions

dims = TexDimensions("../paper.tex")
print(dims)
print(dims.COLUMNWIDTH_IN)
```

- [`mnras.tex`](/Users/dagfev/Documents/starwinds/mnras-style/mnras.tex) is a tiny example that writes those lines to the log and prints the native TeX values in the compiled PDF, with a note that Matplotlib should use `pt / 72.27`.
- With the currently installed `mnras` class (`v3.2`, `2023/07/20`), that probe reports `244pt`, `508pt`, and `682pt`.
- Older layouts used `240pt` and `504pt`; the switch to `244pt` and `508pt` appears in `mnras` `v3.1` (`2020-06-11`).

The bundled style enables:

- `text.usetex: True`
- `newtxtext` and `newtxmath` in the LaTeX preamble
- `siunitx` and `amsmath`
- the MNRAS-oriented serif font and default figure DPI

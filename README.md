# mnras_style

Small shared MNRAS plotting helpers and stylesheet extracted from older
plotting utilities.

Default workflow: install the package and import it directly. Avoid adding the
source tree to `sys.path` inside plotting scripts.

The package includes:

- `apply_mnras_style()` to load the bundled Matplotlib stylesheet
- `figure_width()` and `scale_figure()` helpers for one- and two-column figures
- `get_figure()` for a quick styled figure
- `custom_preamble()` and `monkeypatch()` for LaTeX-heavy workflows

Install it locally with:

```bash
pip install -e /Users/dagfev/Documents/starwinds/mnras-style
```

Basic usage:

```python
from mnras_style import apply_mnras_style, figure_width

apply_mnras_style()
width = figure_width(columns=2)
```

There is also a compatibility module so older code can migrate gradually:

```python
from mnras_style import mnras_plot

mnras_plot.ensure_mnras_stylesheet()
```

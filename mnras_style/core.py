from __future__ import annotations

import logging
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt

log = logging.getLogger(__name__)

MNRAS_SINGLE_WIDTH_IN = 3.3209
MNRAS_DOUBLE_WIDTH_IN = 6.9738

# Compatibility aliases for older notebooks and scripts.
_mnras_single_width_in = MNRAS_SINGLE_WIDTH_IN
_mnras_double_width_in = MNRAS_DOUBLE_WIDTH_IN

_STYLE_PATH = Path(__file__).with_name("mnras_matplotlibrc")


def apply_mnras_style() -> None:
    """Load or reload the bundled Matplotlib style sheet."""
    plt.style.use(_STYLE_PATH)
    log.debug("Using style %s", matplotlib.matplotlib_fname())


def apply_style() -> None:
    """Short alias for apply_mnras_style()."""
    apply_mnras_style()


def ensure_mnras_stylesheet() -> None:
    """Compatibility alias for older code."""
    apply_mnras_style()


def figure_width(columns: int = 1) -> float:
    """Return the target MNRAS figure width in inches."""
    if columns == 1:
        return MNRAS_SINGLE_WIDTH_IN
    if columns == 2:
        return MNRAS_DOUBLE_WIDTH_IN
    raise ValueError("columns must be 1 or 2")


def get_figure(columns: int = 1, width_to_height: float = 1.618, draft: bool = False):
    """Create a styled figure and scale it to an MNRAS column width."""
    apply_mnras_style()
    fig, ax = plt.subplots()

    if draft:
        fig.patch.set_facecolor("lightgreen")

    fig.set_size_inches(width_to_height, 1)
    scale_figure(fig, columns=columns)
    return fig, ax


def scale_figure(fig, columns: int = 1):
    """Scale an existing figure to an MNRAS one- or two-column width."""
    apply_mnras_style()

    initial_width, initial_height = fig.get_size_inches()
    target_width = figure_width(columns=columns)
    width_ratio = target_width / initial_width
    fig.set_size_inches(initial_width * width_ratio, initial_height * width_ratio)
    log.info("Set figure size to width=%f, height=%f", *fig.get_size_inches())
    return fig


# Legacy workaround for older Matplotlib releases. Recent Matplotlib versions
# already handle the textcomp/newtxtext preamble interaction internally.
def monkeypatch() -> None:
    r"""Patch Matplotlib's TeX manager to drop a trailing textcomp preamble."""
    tex_manager = matplotlib.texmanager.TexManager
    current = tex_manager.get_font_config

    if current == _monkeypatch_wrapper:
        log.debug("Monkey patch already applied.")
        return

    if not hasattr(tex_manager, "_original_get_font_config"):
        tex_manager._original_get_font_config = current

    tex_manager.get_font_config = _monkeypatch_wrapper


def _monkeypatch_wrapper(self, *args, **kwargs):
    r"""Remove a trailing \usepackage{textcomp} from the generated preamble."""
    val = self._original_get_font_config(*args, **kwargs)
    preamble = getattr(self, "_font_preamble", "")

    if preamble.endswith(r"\usepackage{textcomp}"):
        self._font_preamble = preamble[: -len(r"\usepackage{textcomp}")]
        log.info("Removed trailing textcomp from Matplotlib TeX preamble.")

    return val


def custom_preamble() -> None:
    """Apply a LaTeX preamble suited for MNRAS manuscript figures."""
    apply_mnras_style()

    matplotlib.rcParams.update(
        {
            "font.family": "serif",
            "text.usetex": True,
            "pgf.rcfonts": True,
            "pgf.preamble": r"\usepackage{siunitx}",
            "text.latex.preamble": (
                r"\usepackage{newtxtext}"
                r"\usepackage{newtxmath}"
                r"\usepackage[T1]{fontenc}"
                r"\usepackage{ae,aecompl}"
                r"\usepackage{siunitx}"
                r"\usepackage{amsmath}"
            ),
        }
    )

"""Compatibility wrapper for older mnras_plot-style imports."""

from .core import (
    MNRAS_DOUBLE_WIDTH_IN,
    MNRAS_SINGLE_WIDTH_IN,
    _mnras_double_width_in,
    _mnras_single_width_in,
    apply_mnras_style,
    apply_style,
    custom_preamble,
    ensure_mnras_stylesheet,
    figure_width,
    get_figure,
    monkeypatch,
    scale_figure,
)

__all__ = [
    "MNRAS_DOUBLE_WIDTH_IN",
    "MNRAS_SINGLE_WIDTH_IN",
    "_mnras_double_width_in",
    "_mnras_single_width_in",
    "apply_mnras_style",
    "apply_style",
    "custom_preamble",
    "ensure_mnras_stylesheet",
    "figure_width",
    "get_figure",
    "monkeypatch",
    "scale_figure",
]

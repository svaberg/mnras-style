from pathlib import Path
import re

# TeX points: 72.27 pt = 1 in.
PT_PER_IN = 72.27


class TexDimensions:
    """TeX layout dimensions scraped from a TeX log.

    Values are stored in native TeX points. With no ``tex_path``, the instance
    uses the older MNRAS defaults: 240pt column width, 504pt text width, and
    682pt text height.
    """

    def __init__(self, tex_path=None):
        """Load dimensions from ``tex_path`` or fall back to the old defaults.

        ``tex_path`` should point to the TeX source; the matching ``.log`` file
        is read for ``COLUMNWIDTH=``, ``TEXTWIDTH=``, and ``TEXTHEIGHT=`` lines.
        If the log file is missing, or if those tagged lines were not emitted,
        an exception explains what needs to be added and recompiled.
        """
        self.source = "defaults"
        self.COLUMNWIDTH = 240.0
        self.TEXTWIDTH = 504.0
        self.TEXTHEIGHT = 682.0

        if tex_path is None:
            return

        log_path = Path(tex_path).with_suffix(".log")

        if not log_path.exists():
            raise FileNotFoundError(
                f"No log file found for {tex_path} at {log_path}. Compile the TeX file first."
            )

        text = log_path.read_text(errors="ignore")

        for key in ("COLUMNWIDTH", "TEXTWIDTH", "TEXTHEIGHT"):
            match = re.search(rf"^{key}=([0-9.]+)pt$", text, re.M)
            if not match:
                raise ValueError(
                    f"{log_path} does not contain the required tagged lines. "
                    "Add these lines to the TeX file and recompile:\n"
                    r"\typeout{COLUMNWIDTH=\the\columnwidth}" "\n"
                    r"\typeout{TEXTWIDTH=\the\textwidth}" "\n"
                    r"\typeout{TEXTHEIGHT=\the\textheight}"
                )
            setattr(self, key, float(match[1]))

        self.source = str(log_path)

    @property
    def COLUMNWIDTH_IN(self):
        """Column width converted from TeX points to inches."""
        return self.COLUMNWIDTH / PT_PER_IN

    @property
    def TEXTWIDTH_IN(self):
        """Text width converted from TeX points to inches."""
        return self.TEXTWIDTH / PT_PER_IN

    @property
    def TEXTHEIGHT_IN(self):
        """Text height converted from TeX points to inches."""
        return self.TEXTHEIGHT / PT_PER_IN

    def __repr__(self):
        return f"TexDimensions(source={self.source}, COLUMNWIDTH={self.COLUMNWIDTH}pt, TEXTWIDTH={self.TEXTWIDTH}pt, TEXTHEIGHT={self.TEXTHEIGHT}pt)"

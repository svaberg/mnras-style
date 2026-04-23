from pathlib import Path
import re

PT_PER_IN = 72.27
_PATTERN = re.compile(r"^(COLUMNWIDTH|TEXTWIDTH|TEXTHEIGHT)=([0-9.]+)pt$")

# Older MNRAS layouts used 42pc text width and 2pc column separation,
# which gives 240pt column width and 504pt text width. The text height is 682pt.
DEFAULT_COLUMNWIDTH = 240.0
DEFAULT_TEXTWIDTH = 504.0
DEFAULT_TEXTHEIGHT = 682.0


class TexDimensions:
    """TeX layout dimensions in points, either from defaults or scraped from a TeX log."""

    def __init__(self, tex_path=None):
        self.source = "defaults"
        self.COLUMNWIDTH = DEFAULT_COLUMNWIDTH
        self.TEXTWIDTH = DEFAULT_TEXTWIDTH
        self.TEXTHEIGHT = DEFAULT_TEXTHEIGHT

        if tex_path is None:
            return

        log_path = Path(tex_path).with_suffix(".log")

        if not log_path.exists():
            raise FileNotFoundError(
                f"No log file found for {tex_path} at {log_path}. Compile the TeX file first."
            )

        values = {
            match[1]: float(match[2])
            for line in log_path.read_text(errors="ignore").splitlines()
            if (match := _PATTERN.match(line.strip()))
        }

        if set(values) != {"COLUMNWIDTH", "TEXTWIDTH", "TEXTHEIGHT"}:
            raise ValueError(
                f"{log_path} does not contain the required tagged lines. "
                "Add these lines to the TeX file and recompile:\n"
                r"\typeout{COLUMNWIDTH=\the\columnwidth}" "\n"
                r"\typeout{TEXTWIDTH=\the\textwidth}" "\n"
                r"\typeout{TEXTHEIGHT=\the\textheight}"
            )

        self.source = str(log_path)
        self.COLUMNWIDTH = values["COLUMNWIDTH"]
        self.TEXTWIDTH = values["TEXTWIDTH"]
        self.TEXTHEIGHT = values["TEXTHEIGHT"]

    @property
    def COLUMNWIDTH_IN(self):
        return self.COLUMNWIDTH / PT_PER_IN

    @property
    def TEXTWIDTH_IN(self):
        return self.TEXTWIDTH / PT_PER_IN

    @property
    def TEXTHEIGHT_IN(self):
        return self.TEXTHEIGHT / PT_PER_IN

    def __repr__(self):
        return (
            "TexDimensions("
            f"source={self.source}, "
            f"COLUMNWIDTH={self.COLUMNWIDTH}pt, "
            f"TEXTWIDTH={self.TEXTWIDTH}pt, "
            f"TEXTHEIGHT={self.TEXTHEIGHT}pt"
            ")"
        )

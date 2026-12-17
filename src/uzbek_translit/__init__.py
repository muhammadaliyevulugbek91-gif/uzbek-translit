"""uzbek-translit — O'zbek lotin ↔ kirill o'giruvchi."""

from .core import (
    OKINA,
    TUTUQ,
    detect_script,
    normalize_apostrophes,
    to_cyrillic,
    to_latin,
    transliterate,
)

__all__ = [
    "OKINA",
    "TUTUQ",
    "detect_script",
    "normalize_apostrophes",
    "to_cyrillic",
    "to_latin",
    "transliterate",
]
__version__ = "0.1.0"

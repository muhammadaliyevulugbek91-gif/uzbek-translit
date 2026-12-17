"""O'zbek lotin va kirill yozuvlari orasida o'girish.

Uzbek Latin <-> Cyrillic transliteration following the official
1995 Latin alphabet (with the 2021 recommended apostrophe characters).
"""

from __future__ import annotations

import re

# Standart belgilar / canonical characters
OKINA = "\u02bb"  # ʻ  — oʻ, gʻ uchun
TUTUQ = "\u02bc"  # ʼ  — tutuq belgisi (maʼno)

_APOSTROPHES = "'`\u2018\u2019\u02bb\u02bc\u00b4"

_CYR_VOWELS = set("аеёиоуўэюяы")
_LAT_VOWELS = set("aeiou")

_CYR_TO_LAT = {
    "а": "a", "б": "b", "в": "v", "г": "g", "ғ": "g" + OKINA, "д": "d",
    "ё": "yo", "ж": "j", "з": "z", "и": "i", "й": "y", "к": "k",
    "қ": "q", "л": "l", "м": "m", "н": "n", "о": "o", "п": "p",
    "р": "r", "с": "s", "т": "t", "у": "u", "ў": "o" + OKINA, "ф": "f",
    "х": "x", "ҳ": "h", "ч": "ch", "ш": "sh", "щ": "sh", "ъ": TUTUQ,
    "ы": "i", "ь": "", "э": "e", "ю": "yu", "я": "ya",
}

_LAT_DIGRAPHS = {
    "o" + OKINA: "ў", "g" + OKINA: "ғ", "sh": "ш", "ch": "ч",
    "yo": "ё", "yu": "ю", "ya": "я", "ye": "е",
}

_LAT_TO_CYR = {
    "a": "а", "b": "б", "c": "ц", "d": "д", "f": "ф", "g": "г", "h": "ҳ",
    "i": "и", "j": "ж", "k": "к", "l": "л", "m": "м", "n": "н", "o": "о",
    "p": "п", "q": "қ", "r": "р", "s": "с", "t": "т", "u": "у", "v": "в",
    "w": "в", "x": "х", "y": "й", "z": "з", TUTUQ: "ъ",
}


def normalize_apostrophes(text: str) -> str:
    """Turli apostroflarni standart belgilarga keltiradi.

    o' g' o` g‘ ... -> oʻ gʻ (U+02BB);  ma'no -> maʼno (U+02BC).

    >>> normalize_apostrophes("O'zbekiston bog`i ma'no")
    'Oʻzbekiston bogʻi maʼno'
    """
    pattern = re.compile(r"(?<=[A-Za-z])[" + re.escape(_APOSTROPHES) + r"]")

    def repl(m: re.Match) -> str:
        i = m.start()
        prev = text[i - 1]
        nxt = text[i + 1] if i + 1 < len(text) else ""
        if prev in "oOgG":
            return OKINA
        if nxt.isalpha():
            return TUTUQ
        return m.group(0)  # qo'shtirnoq bo'lishi mumkin — tegmaymiz

    return pattern.sub(repl, text)


def _match_case(src: str, out: str, all_caps: bool) -> str:
    if not src[:1].isupper():
        return out
    if all_caps:
        return out.upper()
    return out[:1].upper() + out[1:]


def _word_is_caps(text: str, i: int, step: int = 1) -> bool:
    """Harf turgan so'z to'liq katta harflardami (SHAHAR)?"""
    j = i + step
    if j < len(text) and text[j].isalpha():
        return text[j].isupper()
    k = i - 1
    if k >= 0 and text[k].isalpha():
        return text[k].isupper()
    return False


def to_latin(text: str) -> str:
    """Kirill yozuvini lotinga o'giradi.

    >>> to_latin("Ўзбекистон Республикаси")
    'Oʻzbekiston Respublikasi'
    """
    out = []
    for i, ch in enumerate(text):
        low = ch.lower()
        prev = text[i - 1].lower() if i > 0 else ""
        if low == "е":
            # so'z boshida, unlidan yoki ъ/ь dan keyin -> ye
            lat = "ye" if (not prev.isalpha() or prev in _CYR_VOWELS or prev in "ъь") else "e"
        elif low == "ц":
            lat = "ts" if prev in _CYR_VOWELS else "s"
        elif low == "с" and i + 1 < len(text) and text[i + 1].lower() == "ҳ":
            lat = "s" + TUTUQ  # Исҳоқ -> Isʼhoq (sh bilan adashmasligi uchun)
        elif low in _CYR_TO_LAT:
            lat = _CYR_TO_LAT[low]
        else:
            out.append(ch)
            continue
        out.append(_match_case(ch, lat, _word_is_caps(text, i)))
    return "".join(out)


def to_cyrillic(text: str) -> str:
    """Lotin yozuvini kirillga o'giradi.

    >>> to_cyrillic("Oʻzbekiston Respublikasi")
    'Ўзбекистон Республикаси'
    """
    text = normalize_apostrophes(text)
    out = []
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        low = ch.lower()
        prev = text[i - 1].lower() if i > 0 else ""
        nxt = text[i + 1].lower() if i + 1 < n else ""

        # s'h / c'h — ajratuvchi tutuq: Is'hoq -> Исҳоқ
        if ch == TUTUQ and prev in "sc" and nxt == "h":
            i += 1
            continue

        pair = text[i:i + 2].lower()
        # yoʻl -> йўл (y + oʻ, yo emas)
        if low == "y" and text[i + 1:i + 3].lower() == "o" + OKINA:
            out.append(_match_case(ch, "й", _word_is_caps(text, i)))
            i += 1
            continue
        if pair in _LAT_DIGRAPHS:
            cyr = _LAT_DIGRAPHS[pair]
            all_caps = text[i + 1].isupper() if text[i + 1].isalpha() else _word_is_caps(text, i)
            out.append(_match_case(ch, cyr, all_caps))
            i += 2
            continue
        if low == "e":
            cyr = "э" if (not prev.isalpha() or prev in _LAT_VOWELS) else "е"
        elif low in _LAT_TO_CYR:
            cyr = _LAT_TO_CYR[low]
        else:
            out.append(ch)
            i += 1
            continue
        out.append(_match_case(ch, cyr, _word_is_caps(text, i)))
        i += 1
    return "".join(out)


def detect_script(text: str) -> str:
    """Matn qaysi yozuvda: 'latin', 'cyrillic' yoki 'unknown'."""
    lat = sum(1 for c in text if "a" <= c.lower() <= "z")
    cyr = sum(1 for c in text if "\u0400" <= c <= "\u04ff")
    if lat == cyr == 0:
        return "unknown"
    return "latin" if lat >= cyr else "cyrillic"


def transliterate(text: str) -> str:
    """Yozuvni avtomatik aniqlab, ikkinchisiga o'giradi."""
    return to_latin(text) if detect_script(text) == "cyrillic" else to_cyrillic(text)

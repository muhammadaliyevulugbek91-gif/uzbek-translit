import pytest

from uzbek_translit import (
    detect_script,
    normalize_apostrophes,
    to_cyrillic,
    to_latin,
    transliterate,
)

CASES = [
    ("Ўзбекистон", "Oʻzbekiston"),
    ("Тошкент", "Toshkent"),
    ("ғалаба", "gʻalaba"),
    ("чироқ", "chiroq"),
    ("ёшлар", "yoshlar"),
    ("юлдуз", "yulduz"),
    ("ярим", "yarim"),
    ("ер", "yer"),
    ("мева", "meva"),
    ("маъно", "maʼno"),
    ("шаҳар", "shahar"),
    ("хабар", "xabar"),
    ("йўл", "yoʻl"),
    ("аёл", "ayol"),
    ("поэма", "poema"),
    ("Исҳоқ", "Isʼhoq"),
]


@pytest.mark.parametrize("cyr,lat", CASES)
def test_to_latin(cyr, lat):
    assert to_latin(cyr) == lat


@pytest.mark.parametrize("cyr,lat", CASES)
def test_to_cyrillic(cyr, lat):
    assert to_cyrillic(lat) == cyr


def test_sentence_roundtrip():
    cyr = "Ўзбекистон Республикаси пойтахти — Тошкент шаҳри."
    lat = "Oʻzbekiston Respublikasi poytaxti — Toshkent shahri."
    assert to_latin(cyr) == lat
    assert to_cyrillic(lat) == cyr


def test_uppercase():
    assert to_latin("ШАҲАР") == "SHAHAR"
    assert to_latin("Шаҳар") == "Shahar"
    assert to_cyrillic("SHAHAR") == "ШАҲАР"
    assert to_cyrillic("Shahar") == "Шаҳар"
    assert to_cyrillic("Choʻl") == "Чўл"


def test_ye_after_vowel():
    assert to_latin("оила еди") == "oila yedi"
    assert to_latin("кеча") == "kecha"


def test_ts():
    assert to_latin("цирк") == "sirk"
    assert to_latin("милиция") == "militsiya"


def test_apostrophe_variants():
    for v in ["o'", "o`", "o\u2018", "o\u2019", "o\u02bc"]:
        assert to_cyrillic(v + "zbek") == "ўзбек"
    assert to_cyrillic("tog'") == "тоғ"
    assert to_cyrillic("ma'no") == "маъно"


def test_normalize():
    assert normalize_apostrophes("O'zbekiston bog`i ma'no") == "Oʻzbekiston bogʻi maʼno"
    # qo'shtirnoq sifatida ishlatilgan apostrofga tegmaydi
    assert normalize_apostrophes("'salom'") == "'salom'"


def test_non_letters_kept():
    assert to_latin("2026-йил, 17 декабр!") == "2026-yil, 17 dekabr!"


def test_detect_and_auto():
    assert detect_script("Салом") == "cyrillic"
    assert detect_script("Salom") == "latin"
    assert detect_script("123") == "unknown"
    assert transliterate("Салом дунё") == "Salom dunyo"
    assert transliterate("Salom dunyo") == "Салом дунё"

"""Buyruq qatori: uzbek-translit [--latin | --cyrillic | --normalize] [MATN]"""

import argparse
import sys

from .core import normalize_apostrophes, to_cyrillic, to_latin, transliterate


def main(argv=None) -> int:
    p = argparse.ArgumentParser(
        prog="uzbek-translit",
        description="O'zbek lotin <-> kirill o'giruvchi. Matn berilmasa stdin'dan o'qiydi.",
    )
    g = p.add_mutually_exclusive_group()
    g.add_argument("-l", "--latin", action="store_true", help="kirilldan lotinga")
    g.add_argument("-c", "--cyrillic", action="store_true", help="lotindan kirillga")
    g.add_argument("-n", "--normalize", action="store_true", help="faqat apostroflarni tuzatish")
    p.add_argument("text", nargs="*", help="o'giriladigan matn")
    a = p.parse_args(argv)

    text = " ".join(a.text) if a.text else sys.stdin.read()
    if a.latin:
        fn = to_latin
    elif a.cyrillic:
        fn = to_cyrillic
    elif a.normalize:
        fn = normalize_apostrophes
    else:
        fn = transliterate
    sys.stdout.write(fn(text))
    if a.text:
        sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# uzbek-translit

O'zbek tilidagi matnni **lotin ↔ kirill** yozuvlari orasida o'giruvchi yengil Python kutubxonasi. Hech qanday qo'shimcha kutubxonaga bog'liq emas.

*A lightweight, dependency-free Python library for Uzbek Latin ↔ Cyrillic transliteration. English summary below.*

## Imkoniyatlar

- Kirill → lotin va lotin → kirill
- Yozuvni avtomatik aniqlash
- Har xil apostroflarni (`o'`, `` o` ``, `o‘`, `o’`) standart `oʻ`, `gʻ`, `ʼ` belgilariga keltirish
- `е` harfining so'z boshida va unlidan keyin `ye` bo'lishi (`ер` → `yer`, `мева` → `meva`)
- `ц` uchun `s`/`ts` qoidasi (`цирк` → `sirk`, `милиция` → `militsiya`)
- `yoʻl` → `йўл`, `Isʼhoq` → `Исҳоқ` kabi qiyin holatlar
- Katta harflarni saqlash (`ШАҲАР` → `SHAHAR`, `Шаҳар` → `Shahar`)
- Buyruq qatori (CLI) vositasi

## O'rnatish

```bash
pip install git+https://github.com/muhammadaliyevulugbek91-gif/uzbek-translit
```

## Ishlatish

```python
from uzbek_translit import to_latin, to_cyrillic, transliterate, normalize_apostrophes

to_latin("Ўзбекистон Республикаси")     # 'Oʻzbekiston Respublikasi'
to_cyrillic("O'zbekiston Respublikasi")  # 'Ўзбекистон Республикаси'
transliterate("Салом дунё")              # 'Salom dunyo' (yozuvni o'zi aniqlaydi)
normalize_apostrophes("bog`i ma'no")     # 'bogʻi maʼno'
```

Buyruq qatorida:

```bash
uzbek-translit "Салом дунё"           # Salom dunyo
uzbek-translit -c "Toshkent shahri"   # Тошкент шаҳри
cat matn.txt | uzbek-translit -l > lotin.txt
```

## Cheklovlar

Rus tilidan kirgan ba'zi so'zlarni lotindan kirillga to'g'ri o'girish uchun lug'at kerak bo'ladi: masalan, `sentabr` so'zi `сентябрь` emas, `сентабр` bo'lib chiqadi (`ь`, `я`, `ц` tiklanmaydi). Bu holatlar uchun istisnolar lug'atini qo'shishda yordamingizni kutamiz.

## Hissa qo'shish

Xato topsangiz yoki yaxshilash g'oyangiz bo'lsa, *issue* oching yoki *pull request* yuboring. Testlarni ishga tushirish:

```bash
pip install pytest
PYTHONPATH=src pytest
```

## English

`uzbek-translit` converts Uzbek text between the Latin and Cyrillic scripts. It handles context rules (`е` → `ye`/`e`, `ц` → `s`/`ts`), normalizes the many apostrophe variants to `ʻ` (U+02BB) and `ʼ` (U+02BC), preserves capitalization and ships with a small CLI. Pull requests are welcome, especially an exceptions dictionary for Russian loanwords.

## Litsenziya

MIT

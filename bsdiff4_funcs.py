"""مولّد تلقائياً — مكتبة bsdiff4 لـ APL.

مكتبة bsdiff4 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bsdiff4، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BSDIFF4_FUNCS = {
    "بسديف_4_تيست": "bsdiff4.test",
    "بسديف_4_فورمات_اقرأ_باتش": "bsdiff4.format.read_patch",
    "بسديف_4_فورمات_اقرأ_بيانات": "bsdiff4.format.read_data",
    "بسديف_4_فورمات_اقرأ_يكساكت": "bsdiff4.format.read_exact",
    "بسديف_4_فورمات_اكتب_باتش": "bsdiff4.format.write_patch",
    "بسديف_4_فورمات_باتش": "bsdiff4.format.patch",
    "بسديف_4_فورمات_باك_كونترول_بلوك": "bsdiff4.format.pack_control_block",
    "بسديف_4_فورمات_باك_هيدير": "bsdiff4.format.pack_header",
    "بسديف_4_فورمات_تشيك_حجم": "bsdiff4.format.check_size",
    "بسديف_4_فورمات_ديف": "bsdiff4.format.diff",
    "بسديف_4_فورمات_فاليدات_كانونيكال": "bsdiff4.format.validate_canonical",
    "بسديف_4_فورمات_ملف_باتش": "bsdiff4.format.file_patch",
    "بسديف_4_فورمات_ملف_باتش_ينبلاك": "bsdiff4.format.file_patch_inplace",
    "بسديف_4_فورمات_ملف_ديف": "bsdiff4.format.file_diff",
    "بسديف_4_فورمات_نون_كانونيكال_خطأ": "bsdiff4.format.NonCanonicalError",
    "بسديف_4_فورمات_ونباك_كونترول_بلوك": "bsdiff4.format.unpack_control_block",
    "بسديف_4_فورمات_ونباك_هيدير": "bsdiff4.format.unpack_header",
    "بسديف_4_كلي_شو_باتش": "bsdiff4.cli.show_patch",
    "بسديف_4_كلي_شو_فيليسيزيس": "bsdiff4.cli.show_filesizes",
    "بسديف_4_كلي_شو_كونترول": "bsdiff4.cli.show_control",
    "بسديف_4_كلي_شو_هيدير": "bsdiff4.cli.show_header",
    "بسديف_4_كلي_مين_بسباتش_4": "bsdiff4.cli.main_bspatch4",
    "بسديف_4_كلي_مين_بسديف_4": "bsdiff4.cli.main_bsdiff4",
    "بسديف_4_كلي_هومان_بايتات": "bsdiff4.cli.human_bytes",
    "بسديف_4_كور_باتش": "bsdiff4.core.patch",
    "بسديف_4_كور_ديف": "bsdiff4.core.diff",
    "بسديف_4_كور_ديكود_صحيح_64": "bsdiff4.core.decode_int64",
    "بسديف_4_كور_سوفيكس_اري": "bsdiff4.core.suffix_array",
    "بسديف_4_كور_ينكود_صحيح_64": "bsdiff4.core.encode_int64",
}

BSDIFF4_CONSTS = {
    "بسديف_4_فورمات_MAGIC": "bsdiff4.format.MAGIC",
    "بسديف_4_كور_بسديف4_فيرسيون": "bsdiff4.core.BSDIFF4_VERSION",
}

IMPORT_MODULES = ['bsdiff4', 'bsdiff4.cli', 'bsdiff4.core', 'bsdiff4.format']
IMPORT_CHECK = r"(?<![\w.])(?:bsdiff4)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BSDIFF4_HELP = [
    "# bsdiff4 - مكتبة bsdiff4 للغة APL",
]

_BSDIFF4_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bsdiff4_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BSDIFF4_CONSTS:
        return BSDIFF4_CONSTS[word]
    if word in BSDIFF4_FUNCS:
        return BSDIFF4_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BSDIFF4_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BSDIFF4_TOKEN.sub(_bsdiff4_replace, text)

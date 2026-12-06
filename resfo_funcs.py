"""مولّد تلقائياً — مكتبة resfo لـ APL.

مكتبة resfo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية resfo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RESFO_FUNCS = {
    "ريسفو_أنواع_إلى_نب_نوع": "resfo.types.to_np_type",
    "ريسفو_أنواع_فروم_نب_دتيب": "resfo.types.from_np_dtype",
    "ريسفو_أنواع_ميس_نوع": "resfo.types.MessType",
    "ريسفو_أنواع_هل_تشاراكتير_نوع": "resfo.types.is_character_type",
    "ريسفو_أنواع_هل_فاليد_نوع": "resfo.types.is_valid_type",
    "ريسفو_اري_ينتري_ريس_اري": "resfo.array_entry.ResArray",
    "ريسفو_اري_ينتري_ريس_اري_اقرأ_اري": "resfo.array_entry.ResArray.read_array",
    "ريسفو_اري_ينتري_ريس_اري_اقرأ_طول": "resfo.array_entry.ResArray.read_length",
    "ريسفو_اري_ينتري_ريس_اري_اقرأ_كيورد": "resfo.array_entry.ResArray.read_keyword",
    "ريسفو_اري_ينتري_ريس_اري_اقرأ_نوع": "resfo.array_entry.ResArray.read_type",
    "ريسفو_اري_ينتري_ريس_اري_بارس": "resfo.array_entry.ResArray.parse",
    "ريسفو_اري_ينتري_ريس_اري_حدّث": "resfo.array_entry.ResArray.update",
    "ريسفو_فورمات_تشيك_كوريكت_نمط": "resfo.format.check_correct_mode",
    "ريسفو_فورمات_جلب_تدفق": "resfo.format.get_stream",
    "ريسفو_فورمات_جويس_فورمات": "resfo.format.guess_format",
    "ريسفو_فورمات_فورمات": "resfo.format.Format",
    "ريسفو_يرورس_ريسفو_اكتب_خطأ": "resfo.errors.ResfoWriteError",
    "ريسفو_يرورس_ريسفو_بارسينج_خطأ": "resfo.errors.ResfoParsingError",
}

RESFO_CONSTS = {
}

IMPORT_MODULES = ['resfo', 'resfo.array_entry', 'resfo.errors', 'resfo.format', 'resfo.read', 'resfo.types', 'resfo.write']
IMPORT_CHECK = r"(?<![\w.])(?:resfo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RESFO_HELP = [
    "# resfo - مكتبة resfo للغة APL",
]

_RESFO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _resfo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RESFO_CONSTS:
        return RESFO_CONSTS[word]
    if word in RESFO_FUNCS:
        return RESFO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RESFO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RESFO_TOKEN.sub(_resfo_replace, text)

"""مولّد تلقائياً — مكتبة gigatoken لـ APL.

مكتبة gigatoken للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gigatoken، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GIGATOKEN_FUNCS = {
    "جيجاتوكين_جيجاتوكين_رس_بريتوكينيزيد_كاونتس": "gigatoken.gigatoken_rs.pretokenized_counts",
    "جيجاتوكين_جيجاتوكين_رس_بريتوكينيزير": "gigatoken.gigatoken_rs.pretokenizer",
    "جيجاتوكين_جيجاتوكين_رس_ترين_ب": "gigatoken.gigatoken_rs.train_bpe",
    "جيجاتوكين_جيجاتوكين_رس_جلب_أقصى_ذاكرة_مؤقتة_بايتات": "gigatoken.gigatoken_rs.get_max_cache_bytes",
    "جيجاتوكين_جيجاتوكين_رس_جلب_هف_توكين": "gigatoken.gigatoken_rs.get_hf_token",
    "جيجاتوكين_جيجاتوكين_رس_حمّل_هف_جسون": "gigatoken.gigatoken_rs.load_hf_json",
    "جيجاتوكين_جيجاتوكين_رس_ضبط_أقصى_ذاكرة_مؤقتة_بايتات": "gigatoken.gigatoken_rs.set_max_cache_bytes",
    "جيجاتوكين_جيجاتوكين_رس_لوكس_ليك_ريبو_يد": "gigatoken.gigatoken_rs.looks_like_repo_id",
    "جيجاتوكين_جيجاتوكين_رس_هوب_ملف": "gigatoken.gigatoken_rs.hub_file",
}

GIGATOKEN_CONSTS = {
}

IMPORT_MODULES = ['gigatoken', 'gigatoken.gigatoken_rs']
IMPORT_CHECK = r"(?<![\w.])(?:gigatoken)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GIGATOKEN_HELP = [
    "# gigatoken - مكتبة gigatoken للغة APL",
]

_GIGATOKEN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gigatoken_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GIGATOKEN_CONSTS:
        return GIGATOKEN_CONSTS[word]
    if word in GIGATOKEN_FUNCS:
        return GIGATOKEN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GIGATOKEN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GIGATOKEN_TOKEN.sub(_gigatoken_replace, text)

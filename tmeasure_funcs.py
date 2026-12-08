"""مولّد تلقائياً — مكتبة tmeasure لـ APL.

مكتبة tmeasure للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tmeasure، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TMEASURE_FUNCS = {
    "تميسور_تيميت": "tmeasure.timeit",
    "تميسور_جلب_رونتيم_ميتريكس": "tmeasure.get_runtime_metrics",
    "تميسور_رونتيم_ميتير": "tmeasure.RuntimeMeter",
    "تميسور_رونتيم_ميتير_جلب_آخر_رونتيميس": "tmeasure.RuntimeMeter.get_last_runtimes",
    "تميسور_رونتيم_ميتير_جلب_آخر_ستاج_رونتيم": "tmeasure.RuntimeMeter.get_last_stage_runtime",
    "تميسور_رونتيم_ميتير_جلب_إجمالي_رونتيم": "tmeasure.RuntimeMeter.get_total_runtime",
    "تميسور_رونتيم_ميتير_جلب_افيراجيد_رونتيميس": "tmeasure.RuntimeMeter.get_averaged_runtimes",
    "تميسور_رونتيم_ميتير_جلب_افيراجيد_ستاج_رونتيم": "tmeasure.RuntimeMeter.get_averaged_stage_runtime",
    "تميسور_رونتيم_ميتير_جلب_رونتيميس": "tmeasure.RuntimeMeter.get_runtimes",
    "تميسور_رونتيم_ميتير_جلب_ستاج_رونتيم": "tmeasure.RuntimeMeter.get_stage_runtime",
}

TMEASURE_CONSTS = {
    "تميسور_TOTAL_كيورد": "tmeasure.TOTAL_KEYWORD",
}

IMPORT_MODULES = ['tmeasure']
IMPORT_CHECK = r"(?<![\w.])(?:tmeasure)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TMEASURE_HELP = [
    "# tmeasure - مكتبة tmeasure للغة APL",
]

_TMEASURE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tmeasure_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TMEASURE_CONSTS:
        return TMEASURE_CONSTS[word]
    if word in TMEASURE_FUNCS:
        return TMEASURE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TMEASURE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TMEASURE_TOKEN.sub(_tmeasure_replace, text)

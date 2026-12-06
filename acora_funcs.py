"""مولّد تلقائياً — مكتبة acora لـ APL.

مكتبة acora للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية acora، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ACORA_FUNCS = {
    "اكورا_اكورا_بويلدير": "acora.AcoraBuilder",
    "اكورا_اكورا_بويلدير_أضف": "acora.AcoraBuilder.add",
    "اكورا_اكورا_بويلدير_بويلد": "acora.AcoraBuilder.build",
    "اكورا_اكورا_بويلدير_حدّث": "acora.AcoraBuilder.update",
    "اكورا_بي_اكورا": "acora.PyAcora",
    "اكورا_بي_اكورا_فيليفيند": "acora.PyAcora.filefind",
    "اكورا_بي_اكورا_فيليفيندال": "acora.PyAcora.filefindall",
    "اكورا_بي_اكورا_فيندال": "acora.PyAcora.findall",
    "اكورا_بي_اكورا_فينديتير": "acora.PyAcora.finditer",
    "اكورا_سيرتش": "acora.search",
    "اكورا_سيرتش_يجنور_كاس": "acora.search_ignore_case",
}

ACORA_CONSTS = {
    "اكورا_FILE_بوفير_SIZE": "acora.FILE_BUFFER_SIZE",
    "اكورا_IS_PY3": "acora.IS_PY3",
}

IMPORT_MODULES = ['acora']
IMPORT_CHECK = r"(?<![\w.])(?:acora)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ACORA_HELP = [
    "# acora - مكتبة acora للغة APL",
]

_ACORA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _acora_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ACORA_CONSTS:
        return ACORA_CONSTS[word]
    if word in ACORA_FUNCS:
        return ACORA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ACORA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ACORA_TOKEN.sub(_acora_replace, text)

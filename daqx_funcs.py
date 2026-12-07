"""مولّد تلقائياً — مكتبة daqx لـ APL.

مكتبة daqx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية daqx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DAQX_FUNCS = {
    "داقكس_باسيداق_او_أساس": "daqx.basedaq.aoBase",
    "داقكس_باسيداق_او_أساس_إيقاف": "daqx.basedaq.aoBase.stop",
    "داقكس_باسيداق_او_أساس_بدء": "daqx.basedaq.aoBase.start",
    "داقكس_باسيداق_او_أساس_بوتداتا": "daqx.basedaq.aoBase.putdata",
    "داقكس_باسيداق_او_أساس_بوتفالوي": "daqx.basedaq.aoBase.putvalue",
    "داقكس_باسيداق_داق_أساس": "daqx.basedaq.daqBase",
    "داقكس_باسيداق_داق_أساس_إعداد_او": "daqx.basedaq.daqBase.config_ao",
    "داقكس_باسيداق_داق_أساس_إعداد_ي": "daqx.basedaq.daqBase.config_ai",
    "داقكس_باسيداق_ي_أساس": "daqx.basedaq.aiBase",
    "داقكس_باسيداق_ي_أساس_إيقاف": "daqx.basedaq.aiBase.stop",
    "داقكس_باسيداق_ي_أساس_بدء": "daqx.basedaq.aiBase.start",
    "داقكس_باسيداق_ي_أساس_جيتداتا": "daqx.basedaq.aiBase.getdata",
    "داقكس_باسيداق_ي_أساس_جيتفالوي": "daqx.basedaq.aiBase.getvalue",
    "داقكس_وتيل_إنشاء_ديفيك": "daqx.util.createDevice",
    "داقكس_وتيل_اسيجنكوارج": "daqx.util.assignkwarg",
    "داقكس_وتيل_جلب_ميثودس": "daqx.util.getMethods",
    "داقكس_وتيل_ربت_تيمير": "daqx.util.rptTimer",
    "داقكس_وتيل_ربت_تيمير_إيقاف": "daqx.util.rptTimer.stop",
    "داقكس_وتيل_ربت_تيمير_بدء": "daqx.util.rptTimer.start",
}

DAQX_CONSTS = {
}

IMPORT_MODULES = ['daqx', 'daqx.basedaq', 'daqx.util']
IMPORT_CHECK = r"(?<![\w.])(?:daqx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DAQX_HELP = [
    "# daqx - مكتبة daqx للغة APL",
]

_DAQX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _daqx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DAQX_CONSTS:
        return DAQX_CONSTS[word]
    if word in DAQX_FUNCS:
        return DAQX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DAQX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DAQX_TOKEN.sub(_daqx_replace, text)

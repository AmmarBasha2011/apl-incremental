"""مولّد تلقائياً — مكتبة incremental لـ APL.

مكتبة incremental للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية incremental، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INCREMENTAL_FUNCS = {
    "ينكريمينتال_جلب_فيرسيون_نص": "incremental.getVersionString",
    "ينكريمينتال_حدّث_شغّل": "incremental.update.run",
    "ينكريمينتال_فيرسيون": "incremental.Version",
    "ينكريمينتال_فيرسيون_أساس": "incremental.Version.base",
    "ينكريمينتال_فيرسيون_بوبليك": "incremental.Version.public",
    "ينكريمينتال_فيرسيون_شورت": "incremental.Version.short",
    "ينكريمينتال_فيرسيون_لوكال": "incremental.Version.local",
    "ينكريمينتال_ينكومبارابل_فيرسيونس": "incremental.IncomparableVersions",
}

INCREMENTAL_CONSTS = {
    "ينكريمينتال_TYPE_تشيكينج": "incremental.TYPE_CHECKING",
}

IMPORT_MODULES = ['incremental', 'incremental.update']
IMPORT_CHECK = r"(?<![\w.])(?:incremental)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INCREMENTAL_HELP = [
    "# incremental - مكتبة incremental للغة APL",
]

_INCREMENTAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _incremental_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INCREMENTAL_CONSTS:
        return INCREMENTAL_CONSTS[word]
    if word in INCREMENTAL_FUNCS:
        return INCREMENTAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INCREMENTAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INCREMENTAL_TOKEN.sub(_incremental_replace, text)

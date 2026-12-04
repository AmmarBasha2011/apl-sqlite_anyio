"""مولّد تلقائياً — مكتبة sqlite_anyio لـ APL.

مكتبة sqlite_anyio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqlite_anyio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQLITE_ANYIO_FUNCS = {
    "سقليت_انيو_سقليت_استثناء_لوجير": "sqlite_anyio.sqlite.exception_logger",
    "سقليت_انيو_سقليت_كورسور": "sqlite_anyio.sqlite.Cursor",
    "سقليت_انيو_سقليت_كورسور_أغلق": "sqlite_anyio.sqlite.Cursor.close",
    "سقليت_انيو_سقليت_كورسور_فيتشال": "sqlite_anyio.sqlite.Cursor.fetchall",
    "سقليت_انيو_سقليت_كورسور_فيتشماني": "sqlite_anyio.sqlite.Cursor.fetchmany",
    "سقليت_انيو_سقليت_كورسور_فيتشون": "sqlite_anyio.sqlite.Cursor.fetchone",
    "سقليت_انيو_سقليت_كورسور_يكسيكوت": "sqlite_anyio.sqlite.Cursor.execute",
    "سقليت_انيو_سقليت_كورسور_يكسيكوتيسكريبت": "sqlite_anyio.sqlite.Cursor.executescript",
    "سقليت_انيو_سقليت_كورسور_يكسيكوتيماني": "sqlite_anyio.sqlite.Cursor.executemany",
    "سقليت_انيو_سقليت_كونيكت": "sqlite_anyio.sqlite.connect",
    "سقليت_انيو_سقليت_كونيكتيون": "sqlite_anyio.sqlite.Connection",
    "سقليت_انيو_سقليت_كونيكتيون_أغلق": "sqlite_anyio.sqlite.Connection.close",
    "سقليت_انيو_سقليت_كونيكتيون_رولباك": "sqlite_anyio.sqlite.Connection.rollback",
    "سقليت_انيو_سقليت_كونيكتيون_كورسور": "sqlite_anyio.sqlite.Connection.cursor",
    "سقليت_انيو_سقليت_كونيكتيون_كوميت": "sqlite_anyio.sqlite.Connection.commit",
    "سقليت_انيو_سقليت_كونيكتيون_يكسيكوت": "sqlite_anyio.sqlite.Connection.execute",
}

SQLITE_ANYIO_CONSTS = {
}

IMPORT_MODULES = ['sqlite_anyio', 'sqlite_anyio.sqlite']
IMPORT_CHECK = r"(?<![\w.])(?:sqlite_anyio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQLITE_ANYIO_HELP = [
    "# sqlite_anyio - مكتبة sqlite_anyio للغة APL",
]

_SQLITE_ANYIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqlite_anyio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQLITE_ANYIO_CONSTS:
        return SQLITE_ANYIO_CONSTS[word]
    if word in SQLITE_ANYIO_FUNCS:
        return SQLITE_ANYIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQLITE_ANYIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQLITE_ANYIO_TOKEN.sub(_sqlite_anyio_replace, text)

"""مولّد تلقائياً — مكتبة fastsimdjson لـ APL.

مكتبة fastsimdjson للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastsimdjson، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTSIMDJSON_FUNCS = {
    "فاستسيمدجسون_JSON_ديكود_خطأ": "fastsimdjson.JSONDecodeError",
    "فاستسيمدجسون_ارو_تدفق": "fastsimdjson.ArrowStream",
    "فاستسيمدجسون_اري": "fastsimdjson.Array",
    "فاستسيمدجسون_اري_اس_قائمة": "fastsimdjson.Array.as_list",
    "فاستسيمدجسون_اري_عند_بوينتير": "fastsimdjson.Array.at_pointer",
    "فاستسيمدجسون_بارس": "fastsimdjson.parse",
    "فاستسيمدجسون_بارس_كثير": "fastsimdjson.parse_many",
    "فاستسيمدجسون_بارس_ملف": "fastsimdjson.parse_file",
    "فاستسيمدجسون_جسون_إلى_مسجباك": "fastsimdjson.json_to_msgpack",
    "فاستسيمدجسون_حمّل": "fastsimdjson.load",
    "فاستسيمدجسون_حمّل_ارو_ملف": "fastsimdjson.load_arrow_file",
    "فاستسيمدجسون_حمّل_ملف": "fastsimdjson.load_file",
    "فاستسيمدجسون_حمّل_ورل": "fastsimdjson.load_url",
    "فاستسيمدجسون_دومب": "fastsimdjson.dumpb",
    "فاستسيمدجسون_دومب_ارو": "fastsimdjson.dumpb_arrow",
    "فاستسيمدجسون_دومب_كثير": "fastsimdjson.dumpb_many",
    "فاستسيمدجسون_دومبس": "fastsimdjson.dumps",
    "فاستسيمدجسون_ديكومبريس": "fastsimdjson.decompress",
    "فاستسيمدجسون_ريليس": "fastsimdjson.release",
    "فاستسيمدجسون_طبّق_كثير": "fastsimdjson.map_many",
    "فاستسيمدجسون_فاليداتيون_خطأ": "fastsimdjson.ValidationError",
    "فاستسيمدجسون_فرّغ": "fastsimdjson.dump",
    "فاستسيمدجسون_فيتش": "fastsimdjson.fetch",
    "فاستسيمدجسون_لودس": "fastsimdjson.loads",
    "فاستسيمدجسون_لودس_ارو": "fastsimdjson.loads_arrow",
    "فاستسيمدجسون_لودس_كثير": "fastsimdjson.loads_many",
    "فاستسيمدجسون_مسجباك_إلى_جسون": "fastsimdjson.msgpack_to_json",
    "فاستسيمدجسون_مينيفي": "fastsimdjson.minify",
    "فاستسيمدجسون_وبجيكت": "fastsimdjson.Object",
    "فاستسيمدجسون_وبجيكت_اس_قاموس": "fastsimdjson.Object.as_dict",
    "فاستسيمدجسون_وبجيكت_جلب": "fastsimdjson.Object.get",
    "فاستسيمدجسون_وبجيكت_عناصر": "fastsimdjson.Object.items",
    "فاستسيمدجسون_وبجيكت_عند_بوينتير": "fastsimdjson.Object.at_pointer",
    "فاستسيمدجسون_وبجيكت_قيم": "fastsimdjson.Object.values",
    "فاستسيمدجسون_وبجيكت_مفاتيح": "fastsimdjson.Object.keys",
}

FASTSIMDJSON_CONSTS = {
    "فاستسيمدجسون_OPT_NAIVE_UTC": "fastsimdjson.OPT_NAIVE_UTC",
    "فاستسيمدجسون_OPT_NON_STR_KEYS": "fastsimdjson.OPT_NON_STR_KEYS",
    "فاستسيمدجسون_OPT_OMIT_ميكروسيكوندس": "fastsimdjson.OPT_OMIT_MICROSECONDS",
    "فاستسيمدجسون_OPT_SORT_KEYS": "fastsimdjson.OPT_SORT_KEYS",
    "فاستسيمدجسون_OPT_UTC_Z": "fastsimdjson.OPT_UTC_Z",
    "فاستسيمدجسون_OPT_ألحق_نيولين": "fastsimdjson.OPT_APPEND_NEWLINE",
    "فاستسيمدجسون_OPT_باسثراوغ_تاريخ_ووقت": "fastsimdjson.OPT_PASSTHROUGH_DATETIME",
    "فاستسيمدجسون_OPT_باسثراوغ_داتاكلاس": "fastsimdjson.OPT_PASSTHROUGH_DATACLASS",
    "فاستسيمدجسون_OPT_باسثراوغ_سوبكلاس": "fastsimdjson.OPT_PASSTHROUGH_SUBCLASS",
    "فاستسيمدجسون_OPT_سيرياليز_NUMPY": "fastsimdjson.OPT_SERIALIZE_NUMPY",
    "فاستسيمدجسون_OPT_سيرياليز_UUID": "fastsimdjson.OPT_SERIALIZE_UUID",
    "فاستسيمدجسون_OPT_سيرياليز_داتاكلاس": "fastsimdjson.OPT_SERIALIZE_DATACLASS",
    "فاستسيمدجسون_OPT_صارم_ينتيجير": "fastsimdjson.OPT_STRICT_INTEGER",
    "فاستسيمدجسون_OPT_يندينت_2": "fastsimdjson.OPT_INDENT_2",
}

IMPORT_MODULES = ['fastsimdjson']
IMPORT_CHECK = r"(?<![\w.])(?:fastsimdjson)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTSIMDJSON_HELP = [
    "# fastsimdjson - مكتبة fastsimdjson للغة APL",
]

_FASTSIMDJSON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastsimdjson_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTSIMDJSON_CONSTS:
        return FASTSIMDJSON_CONSTS[word]
    if word in FASTSIMDJSON_FUNCS:
        return FASTSIMDJSON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTSIMDJSON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTSIMDJSON_TOKEN.sub(_fastsimdjson_replace, text)

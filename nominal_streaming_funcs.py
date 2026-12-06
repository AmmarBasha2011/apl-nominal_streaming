"""مولّد تلقائياً — مكتبة nominal_streaming لـ APL.

مكتبة nominal_streaming للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nominal_streaming، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NOMINAL_STREAMING_FUNCS = {
    "نومينال_ستريمينج_نومينال_داتاسيت_تدفق_نومينال_داتاسيت_تدفق": "nominal_streaming.nominal_dataset_stream.NominalDatasetStream",
    "نومينال_ستريمينج_نومينال_داتاسيت_تدفق_نومينال_داتاسيت_تدفق_أغلق": "nominal_streaming.nominal_dataset_stream.NominalDatasetStream.close",
    "نومينال_ستريمينج_نومينال_داتاسيت_تدفق_نومينال_داتاسيت_تدفق_إلى_ملف": "nominal_streaming.nominal_dataset_stream.NominalDatasetStream.to_file",
    "نومينال_ستريمينج_نومينال_داتاسيت_تدفق_نومينال_داتاسيت_تدفق_إنشاء": "nominal_streaming.nominal_dataset_stream.NominalDatasetStream.create",
    "نومينال_ستريمينج_نومينال_داتاسيت_تدفق_نومينال_داتاسيت_تدفق_افتح": "nominal_streaming.nominal_dataset_stream.NominalDatasetStream.open",
    "نومينال_ستريمينج_نومينال_داتاسيت_تدفق_نومينال_داتاسيت_تدفق_ويث_كور_كونسومير": "nominal_streaming.nominal_dataset_stream.NominalDatasetStream.with_core_consumer",
    "نومينال_ستريمينج_نومينال_داتاسيت_تدفق_نومينال_داتاسيت_تدفق_ويث_ملف_فالباك": "nominal_streaming.nominal_dataset_stream.NominalDatasetStream.with_file_fallback",
    "نومينال_ستريمينج_نومينال_داتاسيت_تدفق_نومينال_داتاسيت_تدفق_ينابل_تسجيل": "nominal_streaming.nominal_dataset_stream.NominalDatasetStream.enable_logging",
    "نومينال_ستريمينج_نومينال_داتاسيت_تدفق_نومينال_داتاسيت_تدفق_ينكويوي": "nominal_streaming.nominal_dataset_stream.NominalDatasetStream.enqueue",
    "نومينال_ستريمينج_نومينال_داتاسيت_تدفق_نومينال_داتاسيت_تدفق_ينكويوي_باتش": "nominal_streaming.nominal_dataset_stream.NominalDatasetStream.enqueue_batch",
    "نومينال_ستريمينج_نومينال_داتاسيت_تدفق_نومينال_داتاسيت_تدفق_ينكويوي_ستروكت": "nominal_streaming.nominal_dataset_stream.NominalDatasetStream.enqueue_struct",
    "نومينال_ستريمينج_نومينال_داتاسيت_تدفق_نومينال_داتاسيت_تدفق_ينكويوي_عشري_اري": "nominal_streaming.nominal_dataset_stream.NominalDatasetStream.enqueue_float_array",
    "نومينال_ستريمينج_نومينال_داتاسيت_تدفق_نومينال_داتاسيت_تدفق_ينكويوي_فروم_قاموس": "nominal_streaming.nominal_dataset_stream.NominalDatasetStream.enqueue_from_dict",
    "نومينال_ستريمينج_نومينال_داتاسيت_تدفق_نومينال_داتاسيت_تدفق_ينكويوي_نص_اري": "nominal_streaming.nominal_dataset_stream.NominalDatasetStream.enqueue_string_array",
    "نومينال_ستريمينج_نومينال_سجل_تدفق_نومينال_سجل_تدفق": "nominal_streaming.nominal_log_stream.NominalLogStream",
    "نومينال_ستريمينج_نومينال_سجل_تدفق_نومينال_سجل_تدفق_أغلق": "nominal_streaming.nominal_log_stream.NominalLogStream.close",
    "نومينال_ستريمينج_نومينال_سجل_تدفق_نومينال_سجل_تدفق_إحصاءات": "nominal_streaming.nominal_log_stream.NominalLogStream.stats",
    "نومينال_ستريمينج_نومينال_سجل_تدفق_نومينال_سجل_تدفق_إلى_ملف": "nominal_streaming.nominal_log_stream.NominalLogStream.to_file",
    "نومينال_ستريمينج_نومينال_سجل_تدفق_نومينال_سجل_تدفق_إنشاء": "nominal_streaming.nominal_log_stream.NominalLogStream.create",
    "نومينال_ستريمينج_نومينال_سجل_تدفق_نومينال_سجل_تدفق_إيقاف_اكسيبتينج_وريتيس": "nominal_streaming.nominal_log_stream.NominalLogStream.stop_accepting_writes",
    "نومينال_ستريمينج_نومينال_سجل_تدفق_نومينال_سجل_تدفق_افتح": "nominal_streaming.nominal_log_stream.NominalLogStream.open",
    "نومينال_ستريمينج_نومينال_سجل_تدفق_نومينال_سجل_تدفق_فلوش": "nominal_streaming.nominal_log_stream.NominalLogStream.flush",
    "نومينال_ستريمينج_نومينال_سجل_تدفق_نومينال_سجل_تدفق_ويث_خيارات": "nominal_streaming.nominal_log_stream.NominalLogStream.with_options",
    "نومينال_ستريمينج_نومينال_سجل_تدفق_نومينال_سجل_تدفق_ويث_كور_كونسومير": "nominal_streaming.nominal_log_stream.NominalLogStream.with_core_consumer",
    "نومينال_ستريمينج_نومينال_سجل_تدفق_نومينال_سجل_تدفق_ويث_ملف_فالباك": "nominal_streaming.nominal_log_stream.NominalLogStream.with_file_fallback",
    "نومينال_ستريمينج_نومينال_سجل_تدفق_نومينال_سجل_تدفق_ينابل_تسجيل": "nominal_streaming.nominal_log_stream.NominalLogStream.enable_logging",
    "نومينال_ستريمينج_نومينال_سجل_تدفق_نومينال_سجل_تدفق_ينكويوي": "nominal_streaming.nominal_log_stream.NominalLogStream.enqueue",
    "نومينال_ستريمينج_نومينال_سجل_تدفق_نومينال_سجل_تدفق_ينكويوي_فروم_قاموس": "nominal_streaming.nominal_log_stream.NominalLogStream.enqueue_from_dict",
}

NOMINAL_STREAMING_CONSTS = {
    "نومينال_ستريمينج_نومينال_داتاسيت_تدفق_TYPE_تشيكينج": "nominal_streaming.nominal_dataset_stream.TYPE_CHECKING",
}

IMPORT_MODULES = ['nominal_streaming', 'nominal_streaming.nominal_dataset_stream', 'nominal_streaming.nominal_log_stream']
IMPORT_CHECK = r"(?<![\w.])(?:nominal_streaming)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NOMINAL_STREAMING_HELP = [
    "# nominal_streaming - مكتبة nominal_streaming للغة APL",
]

_NOMINAL_STREAMING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nominal_streaming_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NOMINAL_STREAMING_CONSTS:
        return NOMINAL_STREAMING_CONSTS[word]
    if word in NOMINAL_STREAMING_FUNCS:
        return NOMINAL_STREAMING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NOMINAL_STREAMING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NOMINAL_STREAMING_TOKEN.sub(_nominal_streaming_replace, text)

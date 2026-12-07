"""مولّد تلقائياً — مكتبة pytest_memray لـ APL.

مكتبة pytest_memray للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_memray، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_MEMRAY_FUNCS = {
    "بيتيست_ميمري_بلوجين_بلوجين_فن": "pytest_memray.plugin.PluginFn",
    "بيتيست_ميمري_بلوجين_بيتيست_ادوبتيون": "pytest_memray.plugin.pytest_addoption",
    "بيتيست_ميمري_بلوجين_بيتيست_كونفيجور": "pytest_memray.plugin.pytest_configure",
    "بيتيست_ميمري_بلوجين_سيكتيون_ميتاداتا": "pytest_memray.plugin.SectionMetadata",
    "بيتيست_ميمري_بلوجين_كلي_هيست": "pytest_memray.plugin.cli_hist",
    "بيتيست_ميمري_بلوجين_ماناجير": "pytest_memray.plugin.Manager",
    "بيتيست_ميمري_بلوجين_ماناجير_بيتيست_بيفونك_استدعاء": "pytest_memray.plugin.Manager.pytest_pyfunc_call",
    "بيتيست_ميمري_بلوجين_ماناجير_بيتيست_تيرمينال_سوماري": "pytest_memray.plugin.Manager.pytest_terminal_summary",
    "بيتيست_ميمري_بلوجين_ماناجير_بيتيست_رونتيست_ماكيريبورت": "pytest_memray.plugin.Manager.pytest_runtest_makereport",
    "بيتيست_ميمري_بلوجين_ماناجير_بيتيست_ريبورت_تيستستاتوس": "pytest_memray.plugin.Manager.pytest_report_teststatus",
    "بيتيست_ميمري_بلوجين_ماناجير_بيتيست_كوليكتيون_موديفيتيمس": "pytest_memray.plugin.Manager.pytest_collection_modifyitems",
    "بيتيست_ميمري_بلوجين_ماناجير_بيتيست_ونكونفيجور": "pytest_memray.plugin.Manager.pytest_unconfigure",
    "بيتيست_ميمري_بلوجين_نتيجة": "pytest_memray.plugin.Result",
    "بيتيست_ميمري_بلوجين_هيستوجرام": "pytest_memray.plugin.histogram",
    "بيتيست_ميمري_ماركس_حد_ليكس": "pytest_memray.marks.limit_leaks",
    "بيتيست_ميمري_ماركس_حد_ليكيد_وبجيكتس": "pytest_memray.marks.limit_leaked_objects",
    "بيتيست_ميمري_ماركس_حد_ميموري": "pytest_memray.marks.limit_memory",
    "بيتيست_ميمري_ماركس_ستاك": "pytest_memray.marks.Stack",
    "بيتيست_ميمري_ماركس_ستاك_فرام": "pytest_memray.marks.StackFrame",
    "بيتيست_ميمري_ماركس_ليكس_صفّي_فونكتيون": "pytest_memray.marks.LeaksFilterFunction",
    "بيتيست_ميمري_ماركس_ليكيد_وبجيكتس_صفّي_فونكتيون": "pytest_memray.marks.LeakedObjectsFilterFunction",
    "بيتيست_ميمري_وتيلس_اكتب_ينابليد_ديريكتوري_اكتيون": "pytest_memray.utils.WriteEnabledDirectoryAction",
    "بيتيست_ميمري_وتيلس_بارس_ميموري_نص": "pytest_memray.utils.parse_memory_string",
    "بيتيست_ميمري_وتيلس_بوسيتيف_صحيح": "pytest_memray.utils.positive_int",
    "بيتيست_ميمري_وتيلس_سيزيوف_فمت": "pytest_memray.utils.sizeof_fmt",
    "بيتيست_ميمري_وتيلس_قيمة_ور_يني": "pytest_memray.utils.value_or_ini",
}

PYTEST_MEMRAY_CONSTS = {
    "بيتيست_ميمري_بلوجين_MAX_فيلينام_طول": "pytest_memray.plugin.MAX_FILENAME_LENGTH",
    "بيتيست_ميمري_بلوجين_N_TOP_الوكس": "pytest_memray.plugin.N_TOP_ALLOCS",
    "بيتيست_ميمري_بلوجين_N_هيستوجرام_BINS": "pytest_memray.plugin.N_HISTOGRAM_BINS",
}

IMPORT_MODULES = ['pytest_memray', 'pytest_memray.marks', 'pytest_memray.plugin', 'pytest_memray.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_memray)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_MEMRAY_HELP = [
    "# pytest_memray - مكتبة pytest_memray للغة APL",
]

_PYTEST_MEMRAY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_memray_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_MEMRAY_CONSTS:
        return PYTEST_MEMRAY_CONSTS[word]
    if word in PYTEST_MEMRAY_FUNCS:
        return PYTEST_MEMRAY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_MEMRAY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_MEMRAY_TOKEN.sub(_pytest_memray_replace, text)

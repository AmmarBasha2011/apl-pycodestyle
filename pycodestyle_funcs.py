"""مولّد تلقائياً — مكتبة pycodestyle لـ APL.

أسلوب كود بايثون.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pycodestyle، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYCODESTYLE_FUNCS = {
    "كود_ستايل_أساس_ريبورت": "pycodestyle.BaseReport",
    "كود_ستايل_أساس_ريبورت_إيقاف": "pycodestyle.BaseReport.stop",
    "كود_ستايل_أساس_ريبورت_بدء": "pycodestyle.BaseReport.start",
    "كود_ستايل_أساس_ريبورت_برينت_إحصاءات": "pycodestyle.BaseReport.print_statistics",
    "كود_ستايل_أساس_ريبورت_برينت_بينتشمارك": "pycodestyle.BaseReport.print_benchmark",
    "كود_ستايل_أساس_ريبورت_جلب_إحصاءات": "pycodestyle.BaseReport.get_statistics",
    "كود_ستايل_أساس_ريبورت_جلب_عدد": "pycodestyle.BaseReport.get_count",
    "كود_ستايل_أساس_ريبورت_جلب_ملف_ريسولتس": "pycodestyle.BaseReport.get_file_results",
    "كود_ستايل_أساس_ريبورت_خطأ": "pycodestyle.BaseReport.error",
    "كود_ستايل_أساس_ريبورت_ينكريمينت_لوجيكال_سطر": "pycodestyle.BaseReport.increment_logical_line",
    "كود_ستايل_أساس_ريبورت_ينيت_ملف": "pycodestyle.BaseReport.init_file",
    "كود_ستايل_اقرأ_إعداد": "pycodestyle.read_config",
    "كود_ستايل_امبيجواوس_يدينتيفير": "pycodestyle.ambiguous_identifier",
    "كود_ستايل_بار_يكسيبت": "pycodestyle.bare_except",
    "كود_ستايل_بارس_وديف": "pycodestyle.parse_udiff",
    "كود_ستايل_بروسيس_خيارات": "pycodestyle.process_options",
    "كود_ستايل_بريك_بعد_بيناري_وبيراتور": "pycodestyle.break_after_binary_operator",
    "كود_ستايل_بريك_قبل_بيناري_وبيراتور": "pycodestyle.break_before_binary_operator",
    "كود_ستايل_بلانك_أسطر": "pycodestyle.blank_lines",
    "كود_ستايل_بيثون_3000_ينفاليد_يسكاب_تسلسل": "pycodestyle.python_3000_invalid_escape_sequence",
    "كود_ستايل_تابس_وبسوليت": "pycodestyle.tabs_obsolete",
    "كود_ستايل_تابس_ور_سباسيس": "pycodestyle.tabs_or_spaces",
    "كود_ستايل_تريلينج_بلانك_أسطر": "pycodestyle.trailing_blank_lines",
    "كود_ستايل_تريلينج_وهيتيسباك": "pycodestyle.trailing_whitespace",
    "كود_ستايل_تشيكير": "pycodestyle.Checker",
    "كود_ستايل_تشيكير_بويلد_توكينس_سطر": "pycodestyle.Checker.build_tokens_line",
    "كود_ستايل_تشيكير_تشيك_است": "pycodestyle.Checker.check_ast",
    "كود_ستايل_تشيكير_تشيك_فيسيكال": "pycodestyle.Checker.check_physical",
    "كود_ستايل_تشيكير_تشيك_كل": "pycodestyle.Checker.check_all",
    "كود_ستايل_تشيكير_تشيك_لوجيكال": "pycodestyle.Checker.check_logical",
    "كود_ستايل_تشيكير_جينيرات_توكينس": "pycodestyle.Checker.generate_tokens",
    "كود_ستايل_تشيكير_ريبورت_ينفاليد_سينتاكس": "pycodestyle.Checker.report_invalid_syntax",
    "كود_ستايل_تشيكير_ريدلين": "pycodestyle.Checker.readline",
    "كود_ستايل_تشيكير_شغّل_تشيك": "pycodestyle.Checker.run_check",
    "كود_ستايل_تشيكير_ميب_تشيك_فيسيكال": "pycodestyle.Checker.maybe_check_physical",
    "كود_ستايل_تشيكير_ينيت_تشيكير_حالة": "pycodestyle.Checker.init_checker_state",
    "كود_ستايل_جلب_بارسير": "pycodestyle.get_parser",
    "كود_ستايل_حدّث_كاونتس": "pycodestyle.update_counts",
    "كود_ستايل_ديف_ريبورت": "pycodestyle.DiffReport",
    "كود_ستايل_ديف_ريبورت_خطأ": "pycodestyle.DiffReport.error",
    "كود_ستايل_ريجيستير_تشيك": "pycodestyle.register_check",
    "كود_ستايل_ريدلينيس": "pycodestyle.readlines",
    "كود_ستايل_ستاندارد_ريبورت": "pycodestyle.StandardReport",
    "كود_ستايل_ستاندارد_ريبورت_جلب_ملف_ريسولتس": "pycodestyle.StandardReport.get_file_results",
    "كود_ستايل_ستاندارد_ريبورت_خطأ": "pycodestyle.StandardReport.error",
    "كود_ستايل_ستاندارد_ريبورت_ينيت_ملف": "pycodestyle.StandardReport.init_file",
    "كود_ستايل_ستدين_جلب_قيمة": "pycodestyle.stdin_get_value",
    "كود_ستايل_ستيل_جويد": "pycodestyle.StyleGuide",
    "كود_ستايل_ستيل_جويد_تشيك_فيليس": "pycodestyle.StyleGuide.check_files",
    "كود_ستايل_ستيل_جويد_جلب_تشيكس": "pycodestyle.StyleGuide.get_checks",
    "كود_ستايل_ستيل_جويد_يجنور_كود": "pycodestyle.StyleGuide.ignore_code",
    "كود_ستايل_ستيل_جويد_يكسكلوديد": "pycodestyle.StyleGuide.excluded",
    "كود_ستايل_ستيل_جويد_ينبوت_دير": "pycodestyle.StyleGuide.input_dir",
    "كود_ستايل_ستيل_جويد_ينبوت_ملف": "pycodestyle.StyleGuide.input_file",
    "كود_ستايل_ستيل_جويد_ينيت_ريبورت": "pycodestyle.StyleGuide.init_report",
    "كود_ستايل_فيلينام_طابق": "pycodestyle.filename_match",
    "كود_ستايل_كومباريسون_إلى_سينجليتون": "pycodestyle.comparison_to_singleton",
    "كود_ستايل_كومباريسون_نوع": "pycodestyle.comparison_type",
    "كود_ستايل_كومباريسون_نيجاتيف": "pycodestyle.comparison_negative",
    "كود_ستايل_كومباوند_ستاتيمينتس": "pycodestyle.compound_statements",
    "كود_ستايل_كونتينويد_يندينتاتيون": "pycodestyle.continued_indentation",
    "كود_ستايل_ماكسيموم_دوك_طول": "pycodestyle.maximum_doc_length",
    "كود_ستايل_ماكسيموم_سطر_طول": "pycodestyle.maximum_line_length",
    "كود_ستايل_ملف_ريبورت": "pycodestyle.FileReport",
    "كود_ستايل_موت_نص": "pycodestyle.mute_string",
    "كود_ستايل_مودول_يمبورتس_عند_توب_من_ملف": "pycodestyle.module_imports_on_top_of_file",
    "كود_ستايل_ميسينج_وهيتيسباك": "pycodestyle.missing_whitespace",
    "كود_ستايل_ميسينج_وهيتيسباك_بعد_كيورد": "pycodestyle.missing_whitespace_after_keyword",
    "كود_ستايل_نورماليز_باثس": "pycodestyle.normalize_paths",
    "كود_ستايل_وهيتيسباك_اراوند_فاصلة": "pycodestyle.whitespace_around_comma",
    "كود_ستايل_وهيتيسباك_اراوند_كيوردس": "pycodestyle.whitespace_around_keywords",
    "كود_ستايل_وهيتيسباك_اراوند_ناميد_باراميتير_يكوالس": "pycodestyle.whitespace_around_named_parameter_equals",
    "كود_ستايل_وهيتيسباك_اراوند_وبيراتور": "pycodestyle.whitespace_around_operator",
    "كود_ستايل_وهيتيسباك_قبل_باراميتيرس": "pycodestyle.whitespace_before_parameters",
    "كود_ستايل_وهيتيسباك_قبل_كومينت": "pycodestyle.whitespace_before_comment",
    "كود_ستايل_يكسباند_يندينت": "pycodestyle.expand_indent",
    "كود_ستايل_يكسبليسيت_سطر_اربط": "pycodestyle.explicit_line_join",
    "كود_ستايل_يكسترانياوس_وهيتيسباك": "pycodestyle.extraneous_whitespace",
    "كود_ستايل_يمبورتس_عند_سيبارات_أسطر": "pycodestyle.imports_on_separate_lines",
    "كود_ستايل_يندينتاتيون": "pycodestyle.indentation",
}

PYCODESTYLE_CONSTS = {
    "كود_ستايل_MAX_DOC_طول": "pycodestyle.MAX_DOC_LENGTH",
    "كود_ستايل_MAX_LINE_طول": "pycodestyle.MAX_LINE_LENGTH",
    "كود_ستايل_USER_إعداد": "pycodestyle.USER_CONFIG",
    "كود_ستايل_افتراضي_استثناء": "pycodestyle.DEFAULT_EXCLUDE",
    "كود_ستايل_افتراضي_يجنور": "pycodestyle.DEFAULT_IGNORE",
    "كود_ستايل_تسترينج_END": "pycodestyle.TSTRING_END",
    "كود_ستايل_تسترينج_START": "pycodestyle.TSTRING_START",
    "كود_ستايل_تسترينج_ميدل": "pycodestyle.TSTRING_MIDDLE",
    "كود_ستايل_فسترينج_END": "pycodestyle.FSTRING_END",
    "كود_ستايل_فسترينج_START": "pycodestyle.FSTRING_START",
    "كود_ستايل_فسترينج_ميدل": "pycodestyle.FSTRING_MIDDLE",
    "كود_ستايل_يندينت_SIZE": "pycodestyle.INDENT_SIZE",
}

IMPORT_MODULES = ['pycodestyle']
IMPORT_CHECK = r"(?<![\w.])(?:pycodestyle)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYCODESTYLE_HELP = [
    "# pycodestyle - أسلوب كود بايثون",
]

_PYCODESTYLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pycodestyle_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYCODESTYLE_CONSTS:
        return PYCODESTYLE_CONSTS[word]
    if word in PYCODESTYLE_FUNCS:
        return PYCODESTYLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYCODESTYLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYCODESTYLE_TOKEN.sub(_pycodestyle_replace, text)

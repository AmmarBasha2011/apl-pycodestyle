Last updated: 2026-12-01

# مكتبة pycodestyle للغة APL

أسلوب كود بايثون. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pycodestyle`.

## التثبيت

```
عمار مكتبة تحميل pycodestyle
```

أو من داخل مشروعك:

```apl
استورد pycodestyle
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pycodestyle`، فلازم تكون متسطبة:

```
pip install pycodestyle
```

## الكلمات اللي بتضيفها

**92 عنصراً عربياً** (الدوال: 80، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كود_ستايل_أساس_ريبورت` | `pycodestyle.BaseReport` | دالة |
| `كود_ستايل_أساس_ريبورت_إيقاف` | `pycodestyle.BaseReport.stop` | دالة |
| `كود_ستايل_أساس_ريبورت_بدء` | `pycodestyle.BaseReport.start` | دالة |
| `كود_ستايل_أساس_ريبورت_برينت_إحصاءات` | `pycodestyle.BaseReport.print_statistics` | دالة |
| `كود_ستايل_أساس_ريبورت_برينت_بينتشمارك` | `pycodestyle.BaseReport.print_benchmark` | دالة |
| `كود_ستايل_أساس_ريبورت_جلب_إحصاءات` | `pycodestyle.BaseReport.get_statistics` | دالة |
| `كود_ستايل_أساس_ريبورت_جلب_عدد` | `pycodestyle.BaseReport.get_count` | دالة |
| `كود_ستايل_أساس_ريبورت_جلب_ملف_ريسولتس` | `pycodestyle.BaseReport.get_file_results` | دالة |
| `كود_ستايل_أساس_ريبورت_خطأ` | `pycodestyle.BaseReport.error` | دالة |
| `كود_ستايل_أساس_ريبورت_ينكريمينت_لوجيكال_سطر` | `pycodestyle.BaseReport.increment_logical_line` | دالة |
| `كود_ستايل_أساس_ريبورت_ينيت_ملف` | `pycodestyle.BaseReport.init_file` | دالة |
| `كود_ستايل_اقرأ_إعداد` | `pycodestyle.read_config` | دالة |
| `كود_ستايل_امبيجواوس_يدينتيفير` | `pycodestyle.ambiguous_identifier` | دالة |
| `كود_ستايل_بار_يكسيبت` | `pycodestyle.bare_except` | دالة |
| `كود_ستايل_بارس_وديف` | `pycodestyle.parse_udiff` | دالة |
| `كود_ستايل_بروسيس_خيارات` | `pycodestyle.process_options` | دالة |
| `كود_ستايل_بريك_بعد_بيناري_وبيراتور` | `pycodestyle.break_after_binary_operator` | دالة |
| `كود_ستايل_بريك_قبل_بيناري_وبيراتور` | `pycodestyle.break_before_binary_operator` | دالة |
| `كود_ستايل_بلانك_أسطر` | `pycodestyle.blank_lines` | دالة |
| `كود_ستايل_بيثون_3000_ينفاليد_يسكاب_تسلسل` | `pycodestyle.python_3000_invalid_escape_sequence` | دالة |
| `كود_ستايل_تابس_وبسوليت` | `pycodestyle.tabs_obsolete` | دالة |
| `كود_ستايل_تابس_ور_سباسيس` | `pycodestyle.tabs_or_spaces` | دالة |
| `كود_ستايل_تريلينج_بلانك_أسطر` | `pycodestyle.trailing_blank_lines` | دالة |
| `كود_ستايل_تريلينج_وهيتيسباك` | `pycodestyle.trailing_whitespace` | دالة |
| `كود_ستايل_تشيكير` | `pycodestyle.Checker` | دالة |
| `كود_ستايل_تشيكير_بويلد_توكينس_سطر` | `pycodestyle.Checker.build_tokens_line` | دالة |
| `كود_ستايل_تشيكير_تشيك_است` | `pycodestyle.Checker.check_ast` | دالة |
| `كود_ستايل_تشيكير_تشيك_فيسيكال` | `pycodestyle.Checker.check_physical` | دالة |
| `كود_ستايل_تشيكير_تشيك_كل` | `pycodestyle.Checker.check_all` | دالة |
| `كود_ستايل_تشيكير_تشيك_لوجيكال` | `pycodestyle.Checker.check_logical` | دالة |
| `كود_ستايل_تشيكير_جينيرات_توكينس` | `pycodestyle.Checker.generate_tokens` | دالة |
| `كود_ستايل_تشيكير_ريبورت_ينفاليد_سينتاكس` | `pycodestyle.Checker.report_invalid_syntax` | دالة |
| `كود_ستايل_تشيكير_ريدلين` | `pycodestyle.Checker.readline` | دالة |
| `كود_ستايل_تشيكير_شغّل_تشيك` | `pycodestyle.Checker.run_check` | دالة |
| `كود_ستايل_تشيكير_ميب_تشيك_فيسيكال` | `pycodestyle.Checker.maybe_check_physical` | دالة |
| `كود_ستايل_تشيكير_ينيت_تشيكير_حالة` | `pycodestyle.Checker.init_checker_state` | دالة |
| `كود_ستايل_جلب_بارسير` | `pycodestyle.get_parser` | دالة |
| `كود_ستايل_حدّث_كاونتس` | `pycodestyle.update_counts` | دالة |
| `كود_ستايل_ديف_ريبورت` | `pycodestyle.DiffReport` | دالة |
| `كود_ستايل_ديف_ريبورت_خطأ` | `pycodestyle.DiffReport.error` | دالة |
| `كود_ستايل_ريجيستير_تشيك` | `pycodestyle.register_check` | دالة |
| `كود_ستايل_ريدلينيس` | `pycodestyle.readlines` | دالة |
| `كود_ستايل_ستاندارد_ريبورت` | `pycodestyle.StandardReport` | دالة |
| `كود_ستايل_ستاندارد_ريبورت_جلب_ملف_ريسولتس` | `pycodestyle.StandardReport.get_file_results` | دالة |
| `كود_ستايل_ستاندارد_ريبورت_خطأ` | `pycodestyle.StandardReport.error` | دالة |
| `كود_ستايل_ستاندارد_ريبورت_ينيت_ملف` | `pycodestyle.StandardReport.init_file` | دالة |
| `كود_ستايل_ستدين_جلب_قيمة` | `pycodestyle.stdin_get_value` | دالة |
| `كود_ستايل_ستيل_جويد` | `pycodestyle.StyleGuide` | دالة |
| `كود_ستايل_ستيل_جويد_تشيك_فيليس` | `pycodestyle.StyleGuide.check_files` | دالة |
| `كود_ستايل_ستيل_جويد_جلب_تشيكس` | `pycodestyle.StyleGuide.get_checks` | دالة |
| `كود_ستايل_ستيل_جويد_يجنور_كود` | `pycodestyle.StyleGuide.ignore_code` | دالة |
| `كود_ستايل_ستيل_جويد_يكسكلوديد` | `pycodestyle.StyleGuide.excluded` | دالة |
| `كود_ستايل_ستيل_جويد_ينبوت_دير` | `pycodestyle.StyleGuide.input_dir` | دالة |
| `كود_ستايل_ستيل_جويد_ينبوت_ملف` | `pycodestyle.StyleGuide.input_file` | دالة |
| `كود_ستايل_ستيل_جويد_ينيت_ريبورت` | `pycodestyle.StyleGuide.init_report` | دالة |
| `كود_ستايل_فيلينام_طابق` | `pycodestyle.filename_match` | دالة |
| `كود_ستايل_كومباريسون_إلى_سينجليتون` | `pycodestyle.comparison_to_singleton` | دالة |
| `كود_ستايل_كومباريسون_نوع` | `pycodestyle.comparison_type` | دالة |
| `كود_ستايل_كومباريسون_نيجاتيف` | `pycodestyle.comparison_negative` | دالة |
| `كود_ستايل_كومباوند_ستاتيمينتس` | `pycodestyle.compound_statements` | دالة |
| `كود_ستايل_كونتينويد_يندينتاتيون` | `pycodestyle.continued_indentation` | دالة |
| `كود_ستايل_ماكسيموم_دوك_طول` | `pycodestyle.maximum_doc_length` | دالة |
| `كود_ستايل_ماكسيموم_سطر_طول` | `pycodestyle.maximum_line_length` | دالة |
| `كود_ستايل_ملف_ريبورت` | `pycodestyle.FileReport` | دالة |
| `كود_ستايل_موت_نص` | `pycodestyle.mute_string` | دالة |
| `كود_ستايل_مودول_يمبورتس_عند_توب_من_ملف` | `pycodestyle.module_imports_on_top_of_file` | دالة |
| `كود_ستايل_ميسينج_وهيتيسباك` | `pycodestyle.missing_whitespace` | دالة |
| `كود_ستايل_ميسينج_وهيتيسباك_بعد_كيورد` | `pycodestyle.missing_whitespace_after_keyword` | دالة |
| `كود_ستايل_نورماليز_باثس` | `pycodestyle.normalize_paths` | دالة |
| `كود_ستايل_وهيتيسباك_اراوند_فاصلة` | `pycodestyle.whitespace_around_comma` | دالة |
| `كود_ستايل_وهيتيسباك_اراوند_كيوردس` | `pycodestyle.whitespace_around_keywords` | دالة |
| `كود_ستايل_وهيتيسباك_اراوند_ناميد_باراميتير_يكوالس` | `pycodestyle.whitespace_around_named_parameter_equals` | دالة |
| `كود_ستايل_وهيتيسباك_اراوند_وبيراتور` | `pycodestyle.whitespace_around_operator` | دالة |
| `كود_ستايل_وهيتيسباك_قبل_باراميتيرس` | `pycodestyle.whitespace_before_parameters` | دالة |
| `كود_ستايل_وهيتيسباك_قبل_كومينت` | `pycodestyle.whitespace_before_comment` | دالة |
| `كود_ستايل_يكسباند_يندينت` | `pycodestyle.expand_indent` | دالة |
| `كود_ستايل_يكسبليسيت_سطر_اربط` | `pycodestyle.explicit_line_join` | دالة |
| `كود_ستايل_يكسترانياوس_وهيتيسباك` | `pycodestyle.extraneous_whitespace` | دالة |
| `كود_ستايل_يمبورتس_عند_سيبارات_أسطر` | `pycodestyle.imports_on_separate_lines` | دالة |
| `كود_ستايل_يندينتاتيون` | `pycodestyle.indentation` | دالة |
| `كود_ستايل_MAX_DOC_طول` | `pycodestyle.MAX_DOC_LENGTH` | ثابت |
| `كود_ستايل_MAX_LINE_طول` | `pycodestyle.MAX_LINE_LENGTH` | ثابت |
| `كود_ستايل_USER_إعداد` | `pycodestyle.USER_CONFIG` | ثابت |
| `كود_ستايل_افتراضي_استثناء` | `pycodestyle.DEFAULT_EXCLUDE` | ثابت |
| `كود_ستايل_افتراضي_يجنور` | `pycodestyle.DEFAULT_IGNORE` | ثابت |
| `كود_ستايل_تسترينج_END` | `pycodestyle.TSTRING_END` | ثابت |
| `كود_ستايل_تسترينج_START` | `pycodestyle.TSTRING_START` | ثابت |
| `كود_ستايل_تسترينج_ميدل` | `pycodestyle.TSTRING_MIDDLE` | ثابت |
| `كود_ستايل_فسترينج_END` | `pycodestyle.FSTRING_END` | ثابت |
| `كود_ستايل_فسترينج_START` | `pycodestyle.FSTRING_START` | ثابت |
| `كود_ستايل_فسترينج_ميدل` | `pycodestyle.FSTRING_MIDDLE` | ثابت |
| `كود_ستايل_يندينت_SIZE` | `pycodestyle.INDENT_SIZE` | ثابت |

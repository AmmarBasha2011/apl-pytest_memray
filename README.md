Last updated: 2026-12-07

# مكتبة pytest_memray للغة APL

مكتبة pytest_memray للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytest_memray`.

## التثبيت

```
عمار مكتبة تحميل pytest_memray
```

أو من داخل مشروعك:

```apl
استورد pytest_memray
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytest_memray`، فلازم تكون متسطبة:

```
pip install pytest-memray
```

## الكلمات اللي بتضيفها

**29 عنصراً عربياً** (الدوال: 26، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتيست_ميمري_بلوجين_بلوجين_فن` | `pytest_memray.plugin.PluginFn` | دالة |
| `بيتيست_ميمري_بلوجين_بيتيست_ادوبتيون` | `pytest_memray.plugin.pytest_addoption` | دالة |
| `بيتيست_ميمري_بلوجين_بيتيست_كونفيجور` | `pytest_memray.plugin.pytest_configure` | دالة |
| `بيتيست_ميمري_بلوجين_سيكتيون_ميتاداتا` | `pytest_memray.plugin.SectionMetadata` | دالة |
| `بيتيست_ميمري_بلوجين_كلي_هيست` | `pytest_memray.plugin.cli_hist` | دالة |
| `بيتيست_ميمري_بلوجين_ماناجير` | `pytest_memray.plugin.Manager` | دالة |
| `بيتيست_ميمري_بلوجين_ماناجير_بيتيست_بيفونك_استدعاء` | `pytest_memray.plugin.Manager.pytest_pyfunc_call` | دالة |
| `بيتيست_ميمري_بلوجين_ماناجير_بيتيست_تيرمينال_سوماري` | `pytest_memray.plugin.Manager.pytest_terminal_summary` | دالة |
| `بيتيست_ميمري_بلوجين_ماناجير_بيتيست_رونتيست_ماكيريبورت` | `pytest_memray.plugin.Manager.pytest_runtest_makereport` | دالة |
| `بيتيست_ميمري_بلوجين_ماناجير_بيتيست_ريبورت_تيستستاتوس` | `pytest_memray.plugin.Manager.pytest_report_teststatus` | دالة |
| `بيتيست_ميمري_بلوجين_ماناجير_بيتيست_كوليكتيون_موديفيتيمس` | `pytest_memray.plugin.Manager.pytest_collection_modifyitems` | دالة |
| `بيتيست_ميمري_بلوجين_ماناجير_بيتيست_ونكونفيجور` | `pytest_memray.plugin.Manager.pytest_unconfigure` | دالة |
| `بيتيست_ميمري_بلوجين_نتيجة` | `pytest_memray.plugin.Result` | دالة |
| `بيتيست_ميمري_بلوجين_هيستوجرام` | `pytest_memray.plugin.histogram` | دالة |
| `بيتيست_ميمري_ماركس_حد_ليكس` | `pytest_memray.marks.limit_leaks` | دالة |
| `بيتيست_ميمري_ماركس_حد_ليكيد_وبجيكتس` | `pytest_memray.marks.limit_leaked_objects` | دالة |
| `بيتيست_ميمري_ماركس_حد_ميموري` | `pytest_memray.marks.limit_memory` | دالة |
| `بيتيست_ميمري_ماركس_ستاك` | `pytest_memray.marks.Stack` | دالة |
| `بيتيست_ميمري_ماركس_ستاك_فرام` | `pytest_memray.marks.StackFrame` | دالة |
| `بيتيست_ميمري_ماركس_ليكس_صفّي_فونكتيون` | `pytest_memray.marks.LeaksFilterFunction` | دالة |
| `بيتيست_ميمري_ماركس_ليكيد_وبجيكتس_صفّي_فونكتيون` | `pytest_memray.marks.LeakedObjectsFilterFunction` | دالة |
| `بيتيست_ميمري_وتيلس_اكتب_ينابليد_ديريكتوري_اكتيون` | `pytest_memray.utils.WriteEnabledDirectoryAction` | دالة |
| `بيتيست_ميمري_وتيلس_بارس_ميموري_نص` | `pytest_memray.utils.parse_memory_string` | دالة |
| `بيتيست_ميمري_وتيلس_بوسيتيف_صحيح` | `pytest_memray.utils.positive_int` | دالة |
| `بيتيست_ميمري_وتيلس_سيزيوف_فمت` | `pytest_memray.utils.sizeof_fmt` | دالة |
| `بيتيست_ميمري_وتيلس_قيمة_ور_يني` | `pytest_memray.utils.value_or_ini` | دالة |
| `بيتيست_ميمري_بلوجين_MAX_فيلينام_طول` | `pytest_memray.plugin.MAX_FILENAME_LENGTH` | ثابت |
| `بيتيست_ميمري_بلوجين_N_TOP_الوكس` | `pytest_memray.plugin.N_TOP_ALLOCS` | ثابت |
| `بيتيست_ميمري_بلوجين_N_هيستوجرام_BINS` | `pytest_memray.plugin.N_HISTOGRAM_BINS` | ثابت |

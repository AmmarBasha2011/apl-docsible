# مكتبة docsible للغة APL

مكتبة docsible للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `docsible`.

## التثبيت

```
عمار مكتبة تحميل docsible
```

أو من داخل مشروعك:

```apl
استورد docsible
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `docsible`، فلازم تكون متسطبة:

```
pip install docsible
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 29، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باي_موجة_ثالثة_كلي_جلب_فيرسيون` | `docsible.cli.get_version` | دالة |
| `باي_موجة_ثالثة_كلي_دوكومينت_رول` | `docsible.cli.document_role` | دالة |
| `باي_موجة_ثالثة_كلي_دوكومينت_كوليكتيون_روليس` | `docsible.cli.document_collection_roles` | دالة |
| `باي_موجة_ثالثة_كلي_ريبلاك_بيتوين_تاجس` | `docsible.cli.replace_between_tags` | دالة |
| `باي_موجة_ثالثة_كلي_ريندير_ريدم_تيمبلات` | `docsible.cli.render_readme_template` | دالة |
| `باي_موجة_ثالثة_كلي_ماناج_دوكسيبل_تاجس` | `docsible.cli.manage_docsible_tags` | دالة |
| `باي_موجة_ثالثة_كلي_ماناج_دوكسيبل_ملف_مفاتيح` | `docsible.cli.manage_docsible_file_keys` | دالة |
| `باي_موجة_ثالثة_وتيلس_جيت_جلب_ريبو_معلومات` | `docsible.utils.git.get_repo_info` | دالة |
| `باي_موجة_ثالثة_وتيلس_جيت_جيت_كوماند_خطأ` | `docsible.utils.git.GitCommandError` | دالة |
| `باي_موجة_ثالثة_وتيلس_جيت_جيت_معلومات_خطأ` | `docsible.utils.git.GitInfoError` | دالة |
| `باي_موجة_ثالثة_وتيلس_جيت_جيت_مهلة_خطأ` | `docsible.utils.git.GitTimeoutError` | دالة |
| `باي_موجة_ثالثة_وتيلس_جيت_كلين_اند_ستاندارديز_ورل` | `docsible.utils.git.clean_and_standardize_url` | دالة |
| `باي_موجة_ثالثة_وتيلس_جيت_نوت_جيت_ريبوسيتوري_خطأ` | `docsible.utils.git.NotGitRepositoryError` | دالة |
| `باي_موجة_ثالثة_وتيلس_سبيسيال_تاسكس_مفاتيح_بروسيس_سبيسيال_تاسك_مفاتيح` | `docsible.utils.special_tasks_keys.process_special_task_keys` | دالة |
| `باي_موجة_ثالثة_وتيلس_سبيسيال_تاسكس_مفاتيح_يسكاب_بيبيس` | `docsible.utils.special_tasks_keys.escape_pipes` | دالة |
| `باي_موجة_ثالثة_وتيلس_ميرميد_بروسيس_تاسكس` | `docsible.utils.mermaid.process_tasks` | دالة |
| `باي_موجة_ثالثة_وتيلس_ميرميد_بريك_نص` | `docsible.utils.mermaid.break_text` | دالة |
| `باي_موجة_ثالثة_وتيلس_ميرميد_جينيرات_ميرميد_بليبوك` | `docsible.utils.mermaid.generate_mermaid_playbook` | دالة |
| `باي_موجة_ثالثة_وتيلس_ميرميد_جينيرات_ميرميد_رول_تاسكس_بير_ملف` | `docsible.utils.mermaid.generate_mermaid_role_tasks_per_file` | دالة |
| `باي_موجة_ثالثة_وتيلس_ميرميد_سانيتيز_فور_تيتل` | `docsible.utils.mermaid.sanitize_for_title` | دالة |
| `باي_موجة_ثالثة_وتيلس_ميرميد_سانيتيز_فور_شرط` | `docsible.utils.mermaid.sanitize_for_condition` | دالة |
| `باي_موجة_ثالثة_وتيلس_ميرميد_سانيتيز_فور_ميرميد_يد` | `docsible.utils.mermaid.sanitize_for_mermaid_id` | دالة |
| `باي_موجة_ثالثة_وتيلس_يامل_جلب_تاسك_سطر_أرقام` | `docsible.utils.yaml.get_task_line_numbers` | دالة |
| `باي_موجة_ثالثة_وتيلس_يامل_جلب_تاسك_كومينتس` | `docsible.utils.yaml.get_task_comments` | دالة |
| `باي_موجة_ثالثة_وتيلس_يامل_جلب_مولتيلين_ينديكاتور` | `docsible.utils.yaml.get_multiline_indicator` | دالة |
| `باي_موجة_ثالثة_وتيلس_يامل_حمّل_يامل_جينيريك` | `docsible.utils.yaml.load_yaml_generic` | دالة |
| `باي_موجة_ثالثة_وتيلس_يامل_حمّل_يامل_فيليس_فروم_دير_كوستوم` | `docsible.utils.yaml.load_yaml_files_from_dir_custom` | دالة |
| `باي_موجة_ثالثة_وتيلس_يامل_حمّل_يامل_ملف_كوستوم` | `docsible.utils.yaml.load_yaml_file_custom` | دالة |
| `باي_موجة_ثالثة_وتيلس_يامل_فاولت_كونستروكتور` | `docsible.utils.yaml.vault_constructor` | دالة |
| `باي_موجة_ثالثة_كلي_دوكسيبل_END_TAG` | `docsible.cli.DOCSIBLE_END_TAG` | ثابت |
| `باي_موجة_ثالثة_كلي_دوكسيبل_START_TAG` | `docsible.cli.DOCSIBLE_START_TAG` | ثابت |

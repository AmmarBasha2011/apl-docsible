"""مولّد تلقائياً — مكتبة docsible لـ APL.

مكتبة docsible للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية docsible، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DOCSIBLE_FUNCS = {
    "باي_موجة_ثالثة_كلي_جلب_فيرسيون": "docsible.cli.get_version",
    "باي_موجة_ثالثة_كلي_دوكومينت_رول": "docsible.cli.document_role",
    "باي_موجة_ثالثة_كلي_دوكومينت_كوليكتيون_روليس": "docsible.cli.document_collection_roles",
    "باي_موجة_ثالثة_كلي_ريبلاك_بيتوين_تاجس": "docsible.cli.replace_between_tags",
    "باي_موجة_ثالثة_كلي_ريندير_ريدم_تيمبلات": "docsible.cli.render_readme_template",
    "باي_موجة_ثالثة_كلي_ماناج_دوكسيبل_تاجس": "docsible.cli.manage_docsible_tags",
    "باي_موجة_ثالثة_كلي_ماناج_دوكسيبل_ملف_مفاتيح": "docsible.cli.manage_docsible_file_keys",
    "باي_موجة_ثالثة_وتيلس_جيت_جلب_ريبو_معلومات": "docsible.utils.git.get_repo_info",
    "باي_موجة_ثالثة_وتيلس_جيت_جيت_كوماند_خطأ": "docsible.utils.git.GitCommandError",
    "باي_موجة_ثالثة_وتيلس_جيت_جيت_معلومات_خطأ": "docsible.utils.git.GitInfoError",
    "باي_موجة_ثالثة_وتيلس_جيت_جيت_مهلة_خطأ": "docsible.utils.git.GitTimeoutError",
    "باي_موجة_ثالثة_وتيلس_جيت_كلين_اند_ستاندارديز_ورل": "docsible.utils.git.clean_and_standardize_url",
    "باي_موجة_ثالثة_وتيلس_جيت_نوت_جيت_ريبوسيتوري_خطأ": "docsible.utils.git.NotGitRepositoryError",
    "باي_موجة_ثالثة_وتيلس_سبيسيال_تاسكس_مفاتيح_بروسيس_سبيسيال_تاسك_مفاتيح": "docsible.utils.special_tasks_keys.process_special_task_keys",
    "باي_موجة_ثالثة_وتيلس_سبيسيال_تاسكس_مفاتيح_يسكاب_بيبيس": "docsible.utils.special_tasks_keys.escape_pipes",
    "باي_موجة_ثالثة_وتيلس_ميرميد_بروسيس_تاسكس": "docsible.utils.mermaid.process_tasks",
    "باي_موجة_ثالثة_وتيلس_ميرميد_بريك_نص": "docsible.utils.mermaid.break_text",
    "باي_موجة_ثالثة_وتيلس_ميرميد_جينيرات_ميرميد_بليبوك": "docsible.utils.mermaid.generate_mermaid_playbook",
    "باي_موجة_ثالثة_وتيلس_ميرميد_جينيرات_ميرميد_رول_تاسكس_بير_ملف": "docsible.utils.mermaid.generate_mermaid_role_tasks_per_file",
    "باي_موجة_ثالثة_وتيلس_ميرميد_سانيتيز_فور_تيتل": "docsible.utils.mermaid.sanitize_for_title",
    "باي_موجة_ثالثة_وتيلس_ميرميد_سانيتيز_فور_شرط": "docsible.utils.mermaid.sanitize_for_condition",
    "باي_موجة_ثالثة_وتيلس_ميرميد_سانيتيز_فور_ميرميد_يد": "docsible.utils.mermaid.sanitize_for_mermaid_id",
    "باي_موجة_ثالثة_وتيلس_يامل_جلب_تاسك_سطر_أرقام": "docsible.utils.yaml.get_task_line_numbers",
    "باي_موجة_ثالثة_وتيلس_يامل_جلب_تاسك_كومينتس": "docsible.utils.yaml.get_task_comments",
    "باي_موجة_ثالثة_وتيلس_يامل_جلب_مولتيلين_ينديكاتور": "docsible.utils.yaml.get_multiline_indicator",
    "باي_موجة_ثالثة_وتيلس_يامل_حمّل_يامل_جينيريك": "docsible.utils.yaml.load_yaml_generic",
    "باي_موجة_ثالثة_وتيلس_يامل_حمّل_يامل_فيليس_فروم_دير_كوستوم": "docsible.utils.yaml.load_yaml_files_from_dir_custom",
    "باي_موجة_ثالثة_وتيلس_يامل_حمّل_يامل_ملف_كوستوم": "docsible.utils.yaml.load_yaml_file_custom",
    "باي_موجة_ثالثة_وتيلس_يامل_فاولت_كونستروكتور": "docsible.utils.yaml.vault_constructor",
}

DOCSIBLE_CONSTS = {
    "باي_موجة_ثالثة_كلي_دوكسيبل_END_TAG": "docsible.cli.DOCSIBLE_END_TAG",
    "باي_موجة_ثالثة_كلي_دوكسيبل_START_TAG": "docsible.cli.DOCSIBLE_START_TAG",
}

IMPORT_MODULES = ['docsible', 'docsible.cli', 'docsible.utils.git', 'docsible.utils.mermaid', 'docsible.utils.special_tasks_keys', 'docsible.utils.yaml']
IMPORT_CHECK = r"(?<![\w.])(?:docsible)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DOCSIBLE_HELP = [
    "# docsible - مكتبة docsible للغة APL",
]

_DOCSIBLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _docsible_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DOCSIBLE_CONSTS:
        return DOCSIBLE_CONSTS[word]
    if word in DOCSIBLE_FUNCS:
        return DOCSIBLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DOCSIBLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DOCSIBLE_TOKEN.sub(_docsible_replace, text)

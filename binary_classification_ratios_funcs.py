"""مولّد تلقائياً — مكتبة binary_classification_ratios لـ APL.

مكتبة binary_classification_ratios للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية binary_classification_ratios، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BINARY_CLASSIFICATION_RATIOS_FUNCS = {
    "بيناري_كلاسيفيكاتيون_راتيوس_راتيوس_بيناري_كلاسيفيكاتيون_راتيوس": "binary_classification_ratios.ratios.BinaryClassificationRatios",
    "بيناري_كلاسيفيكاتيون_راتيوس_راتيوس_بيناري_كلاسيفيكاتيون_راتيوس_اسيرت_أدنى": "binary_classification_ratios.ratios.BinaryClassificationRatios.assert_min",
    "بيناري_كلاسيفيكاتيون_راتيوس_راتيوس_بيناري_كلاسيفيكاتيون_راتيوس_جلب_اكوراسي": "binary_classification_ratios.ratios.BinaryClassificationRatios.get_accuracy",
    "بيناري_كلاسيفيكاتيون_راتيوس_راتيوس_بيناري_كلاسيفيكاتيون_راتيوس_جلب_بريسيسيون": "binary_classification_ratios.ratios.BinaryClassificationRatios.get_precision",
    "بيناري_كلاسيفيكاتيون_راتيوس_راتيوس_بيناري_كلاسيفيكاتيون_راتيوس_جلب_ريكال": "binary_classification_ratios.ratios.BinaryClassificationRatios.get_recall",
    "بيناري_كلاسيفيكاتيون_راتيوس_راتيوس_بيناري_كلاسيفيكاتيون_راتيوس_جلب_سوماري": "binary_classification_ratios.ratios.BinaryClassificationRatios.get_summary",
    "بيناري_كلاسيفيكاتيون_راتيوس_راتيوس_بيناري_كلاسيفيكاتيون_راتيوس_جلب_سوماري_دكت": "binary_classification_ratios.ratios.BinaryClassificationRatios.get_summary_dct",
    "بيناري_كلاسيفيكاتيون_راتيوس_راتيوس_بيناري_كلاسيفيكاتيون_راتيوس_جلب_ف_1_سكور": "binary_classification_ratios.ratios.BinaryClassificationRatios.get_f1_score",
    "بيناري_كلاسيفيكاتيون_راتيوس_سوماري_بيناري_كلاسيفيكاتيون_سوماري": "binary_classification_ratios.summary.BinaryClassificationSummary",
    "بيناري_كلاسيفيكاتيون_راتيوس_سوماري_بيناري_كلاسيفيكاتيون_سوماري_جلب_سوماري": "binary_classification_ratios.summary.BinaryClassificationSummary.get_summary",
    "بيناري_كلاسيفيكاتيون_راتيوس_كلي_كمد_سطر_جلب_كمد_سطر": "binary_classification_ratios.cli.cmd_line.get_cmd_line",
    "بيناري_كلاسيفيكاتيون_راتيوس_كلي_كمد_سطر_كمد_سطر": "binary_classification_ratios.cli.cmd_line.CmdLine",
    "بيناري_كلاسيفيكاتيون_راتيوس_كلي_مين_شغّل": "binary_classification_ratios.cli.main.run",
    "بيناري_كلاسيفيكاتيون_راتيوس_كلي_مين_مين": "binary_classification_ratios.cli.main.main",
}

BINARY_CLASSIFICATION_RATIOS_CONSTS = {
    "بيناري_كلاسيفيكاتيون_راتيوس_كلي_كمد_سطر_HLP_FMT": "binary_classification_ratios.cli.cmd_line.HLP_FMT",
    "بيناري_كلاسيفيكاتيون_راتيوس_كلي_كمد_سطر_PROG": "binary_classification_ratios.cli.cmd_line.PROG",
}

IMPORT_MODULES = ['binary_classification_ratios', 'binary_classification_ratios.cli.cmd_line', 'binary_classification_ratios.cli.main', 'binary_classification_ratios.ratios', 'binary_classification_ratios.summary']
IMPORT_CHECK = r"(?<![\w.])(?:binary_classification_ratios)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BINARY_CLASSIFICATION_RATIOS_HELP = [
    "# binary_classification_ratios - مكتبة binary_classification_ratios للغة APL",
]

_BINARY_CLASSIFICATION_RATIOS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _binary_classification_ratios_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BINARY_CLASSIFICATION_RATIOS_CONSTS:
        return BINARY_CLASSIFICATION_RATIOS_CONSTS[word]
    if word in BINARY_CLASSIFICATION_RATIOS_FUNCS:
        return BINARY_CLASSIFICATION_RATIOS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BINARY_CLASSIFICATION_RATIOS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BINARY_CLASSIFICATION_RATIOS_TOKEN.sub(_binary_classification_ratios_replace, text)

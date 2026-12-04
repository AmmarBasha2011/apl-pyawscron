"""مولّد تلقائياً — مكتبة pyawscron لـ APL.

مكتبة pyawscron للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyawscron، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYAWSCRON_FUNCS = {
    "بياوسكرون_اوسكرون_AWS_كرون": "pyawscron.awscron.AWSCron",
    "بياوسكرون_اوسكرون_AWS_كرون_جلب_التالي_ن_ستشيدول": "pyawscron.awscron.AWSCron.get_next_n_schedule",
    "بياوسكرون_اوسكرون_AWS_كرون_جلب_بريف_ن_ستشيدول": "pyawscron.awscron.AWSCron.get_prev_n_schedule",
    "بياوسكرون_اوسكرون_AWS_كرون_جلب_كل_ستشيدول_بو_داتيس": "pyawscron.awscron.AWSCron.get_all_schedule_bw_dates",
    "بياوسكرون_اوسكرون_AWS_كرون_وكورينك": "pyawscron.awscron.AWSCron.occurrence",
    "بياوسكرون_كومونس_كومونس": "pyawscron.commons.Commons",
    "بياوسكرون_كومونس_كومونس_اري_جد_آخر": "pyawscron.commons.Commons.array_find_last",
    "بياوسكرون_كومونس_كومونس_اري_جد_أول": "pyawscron.commons.Commons.array_find_first",
    "بياوسكرون_كومونس_كومونس_اوس_إلى_بيثون_يوم_من_أسبوع": "pyawscron.commons.Commons.aws_to_python_day_of_week",
    "بياوسكرون_كومونس_كومونس_بيثون_إلى_اوس_يوم_من_أسبوع": "pyawscron.commons.Commons.python_to_aws_day_of_week",
    "بياوسكرون_كومونس_كومونس_تاريخ_ووقت_إلى_ميليسيك": "pyawscron.commons.Commons.datetime_to_millisec",
    "بياوسكرون_كومونس_كومونس_جلب_أيام_من_شهر_فروم_أيام_من_أسبوع": "pyawscron.commons.Commons.get_days_of_month_from_days_of_week",
    "بياوسكرون_كومونس_كومونس_جلب_أيام_من_شهر_فور_L": "pyawscron.commons.Commons.get_days_of_month_for_L",
    "بياوسكرون_كومونس_كومونس_جلب_أيام_من_شهر_فور_W": "pyawscron.commons.Commons.get_days_of_month_for_W",
    "بياوسكرون_كومونس_كومونس_كورينت_ميلي_وقت": "pyawscron.commons.Commons.current_milli_time",
    "بياوسكرون_كومونس_كومونس_هل_ويكدي": "pyawscron.commons.Commons.is_weekday",
    "بياوسكرون_كومونس_كومونس_هل_يوم_ين_شهر": "pyawscron.commons.Commons.is_day_in_month",
    "بياوسكرون_وكورينك_وكورينك": "pyawscron.occurrence.Occurrence",
    "بياوسكرون_وكورينك_وكورينك_التالي": "pyawscron.occurrence.Occurrence.next",
    "بياوسكرون_وكورينك_وكورينك_بريف": "pyawscron.occurrence.Occurrence.prev",
}

PYAWSCRON_CONSTS = {
}

IMPORT_MODULES = ['pyawscron', 'pyawscron.awscron', 'pyawscron.commons', 'pyawscron.occurrence']
IMPORT_CHECK = r"(?<![\w.])(?:pyawscron)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYAWSCRON_HELP = [
    "# pyawscron - مكتبة pyawscron للغة APL",
]

_PYAWSCRON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyawscron_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYAWSCRON_CONSTS:
        return PYAWSCRON_CONSTS[word]
    if word in PYAWSCRON_FUNCS:
        return PYAWSCRON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYAWSCRON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYAWSCRON_TOKEN.sub(_pyawscron_replace, text)

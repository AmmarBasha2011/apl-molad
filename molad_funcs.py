"""مولّد تلقائياً — مكتبة molad لـ APL.

مكتبة molad للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية molad، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOLAD_FUNCS = {
    "مولاد_هيلبير_روش_تشوديش": "molad.helper.RoshChodesh",
    "مولاد_هيلبير_مولاد": "molad.helper.Molad",
    "مولاد_هيلبير_مولاد_ديتيلس": "molad.helper.MoladDetails",
    "مولاد_هيلبير_مولاد_هيلبير": "molad.helper.MoladHelper",
    "مولاد_هيلبير_مولاد_هيلبير_جلب_اكتوال_مولاد": "molad.helper.MoladHelper.get_actual_molad",
    "مولاد_هيلبير_مولاد_هيلبير_جلب_التالي_شهر": "molad.helper.MoladHelper.get_next_month",
    "مولاد_هيلبير_مولاد_هيلبير_جلب_جدات": "molad.helper.MoladHelper.get_gdate",
    "مولاد_هيلبير_مولاد_هيلبير_جلب_روش_تشوديش_أيام": "molad.helper.MoladHelper.get_rosh_chodesh_days",
    "مولاد_هيلبير_مولاد_هيلبير_جلب_شابوس_ميفورتشيم_هيبريو_يوم_من_شهر": "molad.helper.MoladHelper.get_shabbos_mevorchim_hebrew_day_of_month",
    "مولاد_هيلبير_مولاد_هيلبير_جلب_شابوس_ميفورتشيم_ينجليش_تاريخ": "molad.helper.MoladHelper.get_shabbos_mevorchim_english_date",
    "مولاد_هيلبير_مولاد_هيلبير_جلب_كورينت_لوكاتيون": "molad.helper.MoladHelper.get_current_location",
    "مولاد_هيلبير_مولاد_هيلبير_جلب_مولاد": "molad.helper.MoladHelper.get_molad",
    "مولاد_هيلبير_مولاد_هيلبير_جلب_هيبريو_تاريخ": "molad.helper.MoladHelper.get_hebrew_date",
    "مولاد_هيلبير_مولاد_هيلبير_جلب_يوم_من_أسبوع": "molad.helper.MoladHelper.get_day_of_week",
    "مولاد_هيلبير_مولاد_هيلبير_سوموب": "molad.helper.MoladHelper.sumup",
    "مولاد_هيلبير_مولاد_هيلبير_كاري_اند_ريدوك": "molad.helper.MoladHelper.carry_and_reduce",
    "مولاد_هيلبير_مولاد_هيلبير_كونفيرت_إلى_ينجليش": "molad.helper.MoladHelper.convert_to_english",
    "مولاد_هيلبير_مولاد_هيلبير_مولتيبلي_ماتريكس": "molad.helper.MoladHelper.multiply_matrix",
    "مولاد_هيلبير_مولاد_هيلبير_هل_شابوس_ميفورتشيم": "molad.helper.MoladHelper.is_shabbos_mevorchim",
    "مولاد_هيلبير_مولاد_هيلبير_هل_وبكومينج_شابوس_ميفورتشيم": "molad.helper.MoladHelper.is_upcoming_shabbos_mevorchim",
}

MOLAD_CONSTS = {
}

IMPORT_MODULES = ['molad', 'molad.helper']
IMPORT_CHECK = r"(?<![\w.])(?:molad)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOLAD_HELP = [
    "# molad - مكتبة molad للغة APL",
]

_MOLAD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _molad_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOLAD_CONSTS:
        return MOLAD_CONSTS[word]
    if word in MOLAD_FUNCS:
        return MOLAD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOLAD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOLAD_TOKEN.sub(_molad_replace, text)

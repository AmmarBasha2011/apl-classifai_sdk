"""مولّد تلقائياً — مكتبة classifai_sdk لـ APL.

مكتبة classifai للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية classifai، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLASSIFAI_SDK_FUNCS = {
    "كلاسيفي_كلينت_كلاسيف_AI": "classifai.client.ClassifAI",
    "كلاسيفي_كلينت_كلاسيف_AI_جلب_بروجيكت_إحصاءات": "classifai.client.ClassifAI.get_project_stats",
    "كلاسيفي_كلينت_كلاسيف_AI_سوبميت_فيدباك": "classifai.client.ClassifAI.submit_feedback",
    "كلاسيفي_كلينت_كلاسيف_AI_كلاسيفي": "classifai.client.ClassifAI.classify",
    "كلاسيفي_كلينت_كلاسيف_AI_هيلث_تشيك": "classifai.client.ClassifAI.health_check",
    "كلاسيفي_يكسيبتيونس_اوثينتيكاتيون_خطأ": "classifai.exceptions.AuthenticationError",
    "كلاسيفي_يكسيبتيونس_فاليداتيون_خطأ": "classifai.exceptions.ValidationError",
    "كلاسيفي_يكسيبتيونس_كلاسيف_AI_خطأ": "classifai.exceptions.ClassifAIError",
    "كلاسيفي_يكسيبتيونس_معدل_حد_خطأ": "classifai.exceptions.RateLimitError",
    "كلاسيفي_يكسيبتيونس_نوت_فاوند_خطأ": "classifai.exceptions.NotFoundError",
}

CLASSIFAI_SDK_CONSTS = {
}

IMPORT_MODULES = ['classifai', 'classifai.client', 'classifai.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:classifai)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLASSIFAI_SDK_HELP = [
    "# classifai_sdk - مكتبة classifai للغة APL",
]

_CLASSIFAI_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _classifai_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLASSIFAI_SDK_CONSTS:
        return CLASSIFAI_SDK_CONSTS[word]
    if word in CLASSIFAI_SDK_FUNCS:
        return CLASSIFAI_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLASSIFAI_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLASSIFAI_SDK_TOKEN.sub(_classifai_sdk_replace, text)

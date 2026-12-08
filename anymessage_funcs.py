"""مولّد تلقائياً — مكتبة anymessage لـ APL.

مكتبة anymessage للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية anymessage، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANYMESSAGE_FUNCS = {
    "انيميساج_كلينت_أي_ميساج_كلينت": "anymessage.client.AnyMessageClient",
    "انيميساج_كلينت_أي_ميساج_كلينت_جلب_بالانك": "anymessage.client.AnyMessageClient.get_balance",
    "انيميساج_كلينت_أي_ميساج_كلينت_جلب_ميساج": "anymessage.client.AnyMessageClient.get_message",
    "انيميساج_كلينت_أي_ميساج_كلينت_جلب_يميل_كوانتيتي": "anymessage.client.AnyMessageClient.get_email_quantity",
    "انيميساج_كلينت_أي_ميساج_كلينت_ريوردير_يميل": "anymessage.client.AnyMessageClient.reorder_email",
    "انيميساج_كلينت_أي_ميساج_كلينت_كانسيل_يميل": "anymessage.client.AnyMessageClient.cancel_email",
    "انيميساج_كلينت_أي_ميساج_كلينت_وردير_يميل": "anymessage.client.AnyMessageClient.order_email",
}

ANYMESSAGE_CONSTS = {
    "انيميساج_كلينت_BASE_URL": "anymessage.client.BASE_URL",
}

IMPORT_MODULES = ['anymessage', 'anymessage.client']
IMPORT_CHECK = r"(?<![\w.])(?:anymessage)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANYMESSAGE_HELP = [
    "# anymessage - مكتبة anymessage للغة APL",
]

_ANYMESSAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _anymessage_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANYMESSAGE_CONSTS:
        return ANYMESSAGE_CONSTS[word]
    if word in ANYMESSAGE_FUNCS:
        return ANYMESSAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANYMESSAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANYMESSAGE_TOKEN.sub(_anymessage_replace, text)

"""مولّد تلقائياً — مكتبة quart_auth لـ APL.

مكتبة quart_auth للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية quart_auth، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QUART_AUTH_FUNCS = {
    "كوارت_اوث_باسيك_اوث_باسيك_اوث_ريكويريد": "quart_auth.basic_auth.basic_auth_required",
    "كوارت_اوث_باسيك_اوث_وناوثوريزيد_باسيك_اوث": "quart_auth.basic_auth.UnauthorizedBasicAuth",
    "كوارت_اوث_جلوبالس_اوثينتيكاتيد_كلينت": "quart_auth.globals.authenticated_client",
    "كوارت_اوث_جلوبالس_جينيرات_اوث_توكين": "quart_auth.globals.generate_auth_token",
    "كوارت_اوث_جلوبالس_رينيو_لوجين": "quart_auth.globals.renew_login",
    "كوارت_اوث_جلوبالس_لوجاوت_وسير": "quart_auth.globals.logout_user",
    "كوارت_اوث_جلوبالس_لوجين_ريكويريد": "quart_auth.globals.login_required",
    "كوارت_اوث_جلوبالس_لوجين_وسير": "quart_auth.globals.login_user",
    "كوارت_اوث_يكستينسيون_اكتيون": "quart_auth.extension.Action",
    "كوارت_اوث_يكستينسيون_اوث_وسير": "quart_auth.extension.AuthUser",
    "كوارت_اوث_يكستينسيون_كوارت_اوث": "quart_auth.extension.QuartAuth",
    "كوارت_اوث_يكستينسيون_كوارت_اوث_اوثينتيكاتيد_كلينت": "quart_auth.extension.QuartAuth.authenticated_client",
    "كوارت_اوث_يكستينسيون_كوارت_اوث_بعد_ريكويست": "quart_auth.extension.QuartAuth.after_request",
    "كوارت_اوث_يكستينسيون_كوارت_اوث_بعد_ويبسوكيت": "quart_auth.extension.QuartAuth.after_websocket",
    "كوارت_اوث_يكستينسيون_كوارت_اوث_حمّل_بيرير": "quart_auth.extension.QuartAuth.load_bearer",
    "كوارت_اوث_يكستينسيون_كوارت_اوث_حمّل_توكين": "quart_auth.extension.QuartAuth.load_token",
    "كوارت_اوث_يكستينسيون_كوارت_اوث_حمّل_كوكي": "quart_auth.extension.QuartAuth.load_cookie",
    "كوارت_اوث_يكستينسيون_كوارت_اوث_حمّل_وسير": "quart_auth.extension.QuartAuth.load_user",
    "كوارت_اوث_يكستينسيون_كوارت_اوث_ريسولف_وسير": "quart_auth.extension.QuartAuth.resolve_user",
    "كوارت_اوث_يكستينسيون_كوارت_اوث_فرّغ_توكين": "quart_auth.extension.QuartAuth.dump_token",
    "كوارت_اوث_يكستينسيون_كوارت_اوث_لوجاوت_وسير": "quart_auth.extension.QuartAuth.logout_user",
    "كوارت_اوث_يكستينسيون_كوارت_اوث_لوجين_وسير": "quart_auth.extension.QuartAuth.login_user",
    "كوارت_اوث_يكستينسيون_كوارت_اوث_ينيت_اب": "quart_auth.extension.QuartAuth.init_app",
    "كوارت_اوث_يكستينسيون_وناوثوريزيد": "quart_auth.extension.Unauthorized",
}

QUART_AUTH_CONSTS = {
}

IMPORT_MODULES = ['quart_auth', 'quart_auth.basic_auth', 'quart_auth.extension', 'quart_auth.globals']
IMPORT_CHECK = r"(?<![\w.])(?:quart_auth)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QUART_AUTH_HELP = [
    "# quart_auth - مكتبة quart_auth للغة APL",
]

_QUART_AUTH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _quart_auth_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QUART_AUTH_CONSTS:
        return QUART_AUTH_CONSTS[word]
    if word in QUART_AUTH_FUNCS:
        return QUART_AUTH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QUART_AUTH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QUART_AUTH_TOKEN.sub(_quart_auth_replace, text)

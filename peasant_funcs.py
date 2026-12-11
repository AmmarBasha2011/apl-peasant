"""مولّد تلقائياً — مكتبة peasant لـ APL.

مكتبة peasant للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية peasant، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PEASANT_FUNCS = {
    "بيسانت_جلب_اوثور": "peasant.get_author",
    "بيسانت_جلب_اوثور_يميل": "peasant.get_author_email",
    "بيسانت_جلب_فيرسيون": "peasant.get_version",
    "بيسانت_سيرفير_نونسيد": "peasant.server.nonced",
    "بيسانت_سيرفير_نونك_سيرفيك_ميكسين": "peasant.server.NonceServiceMixin",
    "بيسانت_سيرفير_نونك_سيرفيك_ميكسين_استهلك": "peasant.server.NonceServiceMixin.consume",
    "بيسانت_سيرفير_نونك_سيرفيك_ميكسين_امسح": "peasant.server.NonceServiceMixin.clear",
    "بيسانت_سيرفير_نونك_سيرفيك_ميكسين_بروفيديد": "peasant.server.NonceServiceMixin.provided",
    "بيسانت_سيرفير_نونك_سيرفيك_ميكسين_بلوك_ريكويست": "peasant.server.NonceServiceMixin.block_request",
    "بيسانت_سيرفير_نونك_سيرفيك_ميكسين_فروم_ريكويست": "peasant.server.NonceServiceMixin.from_request",
    "بيسانت_سيكوريتي_جوك_إلى_جوك": "peasant.security.jwk.to_jwk",
    "بيسانت_سيكوريتي_جوك_جوس_ب_64": "peasant.security.jwk.jose_b64",
    "بيسانت_سيكوريتي_جوك_رقم_إلى_بايتات": "peasant.security.jwk.number_to_bytes",
    "بيسانت_سيكوريتي_رسا_افتراضي_مفتاح_جين": "peasant.security.rsa.default_key_gen",
    "بيسانت_سيكوريتي_رسا_جينيرات_مفتاح": "peasant.security.rsa.generate_key",
    "بيسانت_سيكوريتي_كيرينج_بيم_إلى_بريفات_مفتاح": "peasant.security.keyring.pem_to_private_key",
    "بيسانت_سيكوريتي_كيرينج_بيم_إلى_بوبليك_مفتاح": "peasant.security.keyring.pem_to_public_key",
    "بيسانت_سيكوريتي_كيرينج_جينيرات_مفتاح": "peasant.security.keyring.generate_key",
    "بيسانت_سيكوريتي_كيرينج_مفتاح_إلى_بيم": "peasant.security.keyring.key_to_pem",
    "بيسانت_سيكوريتي_يك_افتراضي_مفتاح_جين": "peasant.security.ec.default_key_gen",
    "بيسانت_سيكوريتي_يك_جينيرات_مفتاح": "peasant.security.ec.generate_key",
    "بيسانت_كلينت_بروتوكول_اسينك_بيسانت": "peasant.client.protocol.AsyncPeasant",
    "بيسانت_كلينت_بروتوكول_اسينك_بيسانت_ديريكتوري": "peasant.client.protocol.AsyncPeasant.directory",
    "بيسانت_كلينت_بروتوكول_بيسانت": "peasant.client.protocol.Peasant",
    "بيسانت_كلينت_بروتوكول_بيسانت_جديد_نونك": "peasant.client.protocol.Peasant.new_nonce",
    "بيسانت_كلينت_بروتوكول_بيسانت_ديريكتوري": "peasant.client.protocol.Peasant.directory",
    "بيسانت_كلينت_ترانسبورت_ترانسبورت": "peasant.client.transport.Transport",
    "بيسانت_كلينت_ترانسبورت_ترانسبورت_احذف": "peasant.client.transport.Transport.delete",
    "بيسانت_كلينت_ترانسبورت_ترانسبورت_باتش": "peasant.client.transport.Transport.patch",
    "بيسانت_كلينت_ترانسبورت_ترانسبورت_بوت": "peasant.client.transport.Transport.put",
    "بيسانت_كلينت_ترانسبورت_ترانسبورت_بوست": "peasant.client.transport.Transport.post",
    "بيسانت_كلينت_ترانسبورت_ترانسبورت_بوست_اس_جلب": "peasant.client.transport.Transport.post_as_get",
    "بيسانت_كلينت_ترانسبورت_ترانسبورت_جديد_نونك": "peasant.client.transport.Transport.new_nonce",
    "بيسانت_كلينت_ترانسبورت_ترانسبورت_جلب": "peasant.client.transport.Transport.get",
    "بيسانت_كلينت_ترانسبورت_ترانسبورت_جلب_ورل": "peasant.client.transport.Transport.get_url",
    "بيسانت_كلينت_ترانسبورت_ترانسبورت_حدّث_كوارجس": "peasant.client.transport.Transport.update_kwargs",
    "بيسانت_كلينت_ترانسبورت_ترانسبورت_خيارات": "peasant.client.transport.Transport.options",
    "بيسانت_كلينت_ترانسبورت_ترانسبورت_رأس": "peasant.client.transport.Transport.head",
    "بيسانت_كلينت_ترانسبورت_ترانسبورت_ضبط_ديريكتوري": "peasant.client.transport.Transport.set_directory",
    "بيسانت_كلينت_ترانسبورت_ترانسبورت_هل_ريجيستيريد": "peasant.client.transport.Transport.is_registered",
    "بيسانت_كلينت_ترانسبورت_تورنادو_تورنادو_ترانسبورت": "peasant.client.transport_tornado.TornadoTransport",
    "بيسانت_كلينت_ترانسبورت_تورنادو_تورنادو_ترانسبورت_احذف": "peasant.client.transport_tornado.TornadoTransport.delete",
    "بيسانت_كلينت_ترانسبورت_تورنادو_تورنادو_ترانسبورت_باتش": "peasant.client.transport_tornado.TornadoTransport.patch",
    "بيسانت_كلينت_ترانسبورت_تورنادو_تورنادو_ترانسبورت_بوت": "peasant.client.transport_tornado.TornadoTransport.put",
    "بيسانت_كلينت_ترانسبورت_تورنادو_تورنادو_ترانسبورت_بوست": "peasant.client.transport_tornado.TornadoTransport.post",
    "بيسانت_كلينت_ترانسبورت_تورنادو_تورنادو_ترانسبورت_جلب": "peasant.client.transport_tornado.TornadoTransport.get",
    "بيسانت_كلينت_ترانسبورت_تورنادو_تورنادو_ترانسبورت_جلب_هيديرس": "peasant.client.transport_tornado.TornadoTransport.get_headers",
    "بيسانت_كلينت_ترانسبورت_تورنادو_تورنادو_ترانسبورت_خيارات": "peasant.client.transport_tornado.TornadoTransport.options",
    "بيسانت_كلينت_ترانسبورت_تورنادو_تورنادو_ترانسبورت_رأس": "peasant.client.transport_tornado.TornadoTransport.head",
    "بيسانت_كلينت_ترانسبورت_تورنادو_جلب_تورنادو_ريكويست": "peasant.client.transport_tornado.get_tornado_request",
    "بيسانت_كلينت_ترانسبورت_ريكويستس_ريكويستس_ترانسبورت": "peasant.client.transport_requests.RequestsTransport",
    "بيسانت_كلينت_ترانسبورت_ريكويستس_ريكويستس_ترانسبورت_احذف": "peasant.client.transport_requests.RequestsTransport.delete",
    "بيسانت_كلينت_ترانسبورت_ريكويستس_ريكويستس_ترانسبورت_باتش": "peasant.client.transport_requests.RequestsTransport.patch",
    "بيسانت_كلينت_ترانسبورت_ريكويستس_ريكويستس_ترانسبورت_بوت": "peasant.client.transport_requests.RequestsTransport.put",
    "بيسانت_كلينت_ترانسبورت_ريكويستس_ريكويستس_ترانسبورت_بوست": "peasant.client.transport_requests.RequestsTransport.post",
    "بيسانت_كلينت_ترانسبورت_ريكويستس_ريكويستس_ترانسبورت_جلب": "peasant.client.transport_requests.RequestsTransport.get",
    "بيسانت_كلينت_ترانسبورت_ريكويستس_ريكويستس_ترانسبورت_جلب_هيديرس": "peasant.client.transport_requests.RequestsTransport.get_headers",
    "بيسانت_كلينت_ترانسبورت_ريكويستس_ريكويستس_ترانسبورت_خيارات": "peasant.client.transport_requests.RequestsTransport.options",
    "بيسانت_كلينت_ترانسبورت_ريكويستس_ريكويستس_ترانسبورت_رأس": "peasant.client.transport_requests.RequestsTransport.head",
    "بيسانت_كلينت_ترانسبورت_فيكس_ادريس": "peasant.client.transport.fix_address",
    "بيسانت_كلينت_ترانسبورت_كونكات_ورل": "peasant.client.transport.concat_url",
}

PEASANT_CONSTS = {
    "بيسانت_سيكوريتي_رسا_مينيموم_KEY_SIZE": "peasant.security.rsa.MINIMUM_KEY_SIZE",
    "بيسانت_سيكوريتي_كيرينج_مينيموم_KEY_SIZE": "peasant.security.keyring.MINIMUM_KEY_SIZE",
    "بيسانت_كلينت_ترانسبورت_تورنادو_ميثود_GET": "peasant.client.transport_tornado.METHOD_GET",
    "بيسانت_كلينت_ترانسبورت_تورنادو_ميثود_HEAD": "peasant.client.transport_tornado.METHOD_HEAD",
    "بيسانت_كلينت_ترانسبورت_تورنادو_ميثود_PATCH": "peasant.client.transport_tornado.METHOD_PATCH",
    "بيسانت_كلينت_ترانسبورت_تورنادو_ميثود_POST": "peasant.client.transport_tornado.METHOD_POST",
    "بيسانت_كلينت_ترانسبورت_تورنادو_ميثود_PUT": "peasant.client.transport_tornado.METHOD_PUT",
    "بيسانت_كلينت_ترانسبورت_تورنادو_ميثود_احذف": "peasant.client.transport_tornado.METHOD_DELETE",
    "بيسانت_كلينت_ترانسبورت_تورنادو_ميثود_خيارات": "peasant.client.transport_tornado.METHOD_OPTIONS",
    "بيسانت_كلينت_ترانسبورت_ريكويستس_ميثود_GET": "peasant.client.transport_requests.METHOD_GET",
    "بيسانت_كلينت_ترانسبورت_ريكويستس_ميثود_HEAD": "peasant.client.transport_requests.METHOD_HEAD",
    "بيسانت_كلينت_ترانسبورت_ريكويستس_ميثود_PATCH": "peasant.client.transport_requests.METHOD_PATCH",
    "بيسانت_كلينت_ترانسبورت_ريكويستس_ميثود_POST": "peasant.client.transport_requests.METHOD_POST",
    "بيسانت_كلينت_ترانسبورت_ريكويستس_ميثود_PUT": "peasant.client.transport_requests.METHOD_PUT",
    "بيسانت_كلينت_ترانسبورت_ريكويستس_ميثود_احذف": "peasant.client.transport_requests.METHOD_DELETE",
    "بيسانت_كلينت_ترانسبورت_ريكويستس_ميثود_خيارات": "peasant.client.transport_requests.METHOD_OPTIONS",
    "بيسانت_كلينت_ترانسبورت_ميثود_GET": "peasant.client.transport.METHOD_GET",
    "بيسانت_كلينت_ترانسبورت_ميثود_HEAD": "peasant.client.transport.METHOD_HEAD",
    "بيسانت_كلينت_ترانسبورت_ميثود_PATCH": "peasant.client.transport.METHOD_PATCH",
    "بيسانت_كلينت_ترانسبورت_ميثود_POST": "peasant.client.transport.METHOD_POST",
    "بيسانت_كلينت_ترانسبورت_ميثود_PUT": "peasant.client.transport.METHOD_PUT",
    "بيسانت_كلينت_ترانسبورت_ميثود_احذف": "peasant.client.transport.METHOD_DELETE",
    "بيسانت_كلينت_ترانسبورت_ميثود_خيارات": "peasant.client.transport.METHOD_OPTIONS",
}

IMPORT_MODULES = ['peasant', 'peasant.client.protocol', 'peasant.client.transport', 'peasant.client.transport_requests', 'peasant.client.transport_tornado', 'peasant.security.ec', 'peasant.security.jwk', 'peasant.security.keyring', 'peasant.security.rsa', 'peasant.server']
IMPORT_CHECK = r"(?<![\w.])(?:peasant)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PEASANT_HELP = [
    "# peasant - مكتبة peasant للغة APL",
]

_PEASANT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _peasant_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PEASANT_CONSTS:
        return PEASANT_CONSTS[word]
    if word in PEASANT_FUNCS:
        return PEASANT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PEASANT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PEASANT_TOKEN.sub(_peasant_replace, text)

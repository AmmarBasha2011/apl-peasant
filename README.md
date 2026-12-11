# مكتبة peasant للغة APL

مكتبة peasant للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `peasant`.

## التثبيت

```
عمار مكتبة تحميل peasant
```

أو من داخل مشروعك:

```apl
استورد peasant
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `peasant`، فلازم تكون متسطبة:

```
pip install peasant
```

## الكلمات اللي بتضيفها

**84 عنصراً عربياً** (الدوال: 61، الثوابت: 23).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيسانت_جلب_اوثور` | `peasant.get_author` | دالة |
| `بيسانت_جلب_اوثور_يميل` | `peasant.get_author_email` | دالة |
| `بيسانت_جلب_فيرسيون` | `peasant.get_version` | دالة |
| `بيسانت_سيرفير_نونسيد` | `peasant.server.nonced` | دالة |
| `بيسانت_سيرفير_نونك_سيرفيك_ميكسين` | `peasant.server.NonceServiceMixin` | دالة |
| `بيسانت_سيرفير_نونك_سيرفيك_ميكسين_استهلك` | `peasant.server.NonceServiceMixin.consume` | دالة |
| `بيسانت_سيرفير_نونك_سيرفيك_ميكسين_امسح` | `peasant.server.NonceServiceMixin.clear` | دالة |
| `بيسانت_سيرفير_نونك_سيرفيك_ميكسين_بروفيديد` | `peasant.server.NonceServiceMixin.provided` | دالة |
| `بيسانت_سيرفير_نونك_سيرفيك_ميكسين_بلوك_ريكويست` | `peasant.server.NonceServiceMixin.block_request` | دالة |
| `بيسانت_سيرفير_نونك_سيرفيك_ميكسين_فروم_ريكويست` | `peasant.server.NonceServiceMixin.from_request` | دالة |
| `بيسانت_سيكوريتي_جوك_إلى_جوك` | `peasant.security.jwk.to_jwk` | دالة |
| `بيسانت_سيكوريتي_جوك_جوس_ب_64` | `peasant.security.jwk.jose_b64` | دالة |
| `بيسانت_سيكوريتي_جوك_رقم_إلى_بايتات` | `peasant.security.jwk.number_to_bytes` | دالة |
| `بيسانت_سيكوريتي_رسا_افتراضي_مفتاح_جين` | `peasant.security.rsa.default_key_gen` | دالة |
| `بيسانت_سيكوريتي_رسا_جينيرات_مفتاح` | `peasant.security.rsa.generate_key` | دالة |
| `بيسانت_سيكوريتي_كيرينج_بيم_إلى_بريفات_مفتاح` | `peasant.security.keyring.pem_to_private_key` | دالة |
| `بيسانت_سيكوريتي_كيرينج_بيم_إلى_بوبليك_مفتاح` | `peasant.security.keyring.pem_to_public_key` | دالة |
| `بيسانت_سيكوريتي_كيرينج_جينيرات_مفتاح` | `peasant.security.keyring.generate_key` | دالة |
| `بيسانت_سيكوريتي_كيرينج_مفتاح_إلى_بيم` | `peasant.security.keyring.key_to_pem` | دالة |
| `بيسانت_سيكوريتي_يك_افتراضي_مفتاح_جين` | `peasant.security.ec.default_key_gen` | دالة |
| `بيسانت_سيكوريتي_يك_جينيرات_مفتاح` | `peasant.security.ec.generate_key` | دالة |
| `بيسانت_كلينت_بروتوكول_اسينك_بيسانت` | `peasant.client.protocol.AsyncPeasant` | دالة |
| `بيسانت_كلينت_بروتوكول_اسينك_بيسانت_ديريكتوري` | `peasant.client.protocol.AsyncPeasant.directory` | دالة |
| `بيسانت_كلينت_بروتوكول_بيسانت` | `peasant.client.protocol.Peasant` | دالة |
| `بيسانت_كلينت_بروتوكول_بيسانت_جديد_نونك` | `peasant.client.protocol.Peasant.new_nonce` | دالة |
| `بيسانت_كلينت_بروتوكول_بيسانت_ديريكتوري` | `peasant.client.protocol.Peasant.directory` | دالة |
| `بيسانت_كلينت_ترانسبورت_ترانسبورت` | `peasant.client.transport.Transport` | دالة |
| `بيسانت_كلينت_ترانسبورت_ترانسبورت_احذف` | `peasant.client.transport.Transport.delete` | دالة |
| `بيسانت_كلينت_ترانسبورت_ترانسبورت_باتش` | `peasant.client.transport.Transport.patch` | دالة |
| `بيسانت_كلينت_ترانسبورت_ترانسبورت_بوت` | `peasant.client.transport.Transport.put` | دالة |
| `بيسانت_كلينت_ترانسبورت_ترانسبورت_بوست` | `peasant.client.transport.Transport.post` | دالة |
| `بيسانت_كلينت_ترانسبورت_ترانسبورت_بوست_اس_جلب` | `peasant.client.transport.Transport.post_as_get` | دالة |
| `بيسانت_كلينت_ترانسبورت_ترانسبورت_جديد_نونك` | `peasant.client.transport.Transport.new_nonce` | دالة |
| `بيسانت_كلينت_ترانسبورت_ترانسبورت_جلب` | `peasant.client.transport.Transport.get` | دالة |
| `بيسانت_كلينت_ترانسبورت_ترانسبورت_جلب_ورل` | `peasant.client.transport.Transport.get_url` | دالة |
| `بيسانت_كلينت_ترانسبورت_ترانسبورت_حدّث_كوارجس` | `peasant.client.transport.Transport.update_kwargs` | دالة |
| `بيسانت_كلينت_ترانسبورت_ترانسبورت_خيارات` | `peasant.client.transport.Transport.options` | دالة |
| `بيسانت_كلينت_ترانسبورت_ترانسبورت_رأس` | `peasant.client.transport.Transport.head` | دالة |
| `بيسانت_كلينت_ترانسبورت_ترانسبورت_ضبط_ديريكتوري` | `peasant.client.transport.Transport.set_directory` | دالة |
| `بيسانت_كلينت_ترانسبورت_ترانسبورت_هل_ريجيستيريد` | `peasant.client.transport.Transport.is_registered` | دالة |
| `بيسانت_كلينت_ترانسبورت_تورنادو_تورنادو_ترانسبورت` | `peasant.client.transport_tornado.TornadoTransport` | دالة |
| `بيسانت_كلينت_ترانسبورت_تورنادو_تورنادو_ترانسبورت_احذف` | `peasant.client.transport_tornado.TornadoTransport.delete` | دالة |
| `بيسانت_كلينت_ترانسبورت_تورنادو_تورنادو_ترانسبورت_باتش` | `peasant.client.transport_tornado.TornadoTransport.patch` | دالة |
| `بيسانت_كلينت_ترانسبورت_تورنادو_تورنادو_ترانسبورت_بوت` | `peasant.client.transport_tornado.TornadoTransport.put` | دالة |
| `بيسانت_كلينت_ترانسبورت_تورنادو_تورنادو_ترانسبورت_بوست` | `peasant.client.transport_tornado.TornadoTransport.post` | دالة |
| `بيسانت_كلينت_ترانسبورت_تورنادو_تورنادو_ترانسبورت_جلب` | `peasant.client.transport_tornado.TornadoTransport.get` | دالة |
| `بيسانت_كلينت_ترانسبورت_تورنادو_تورنادو_ترانسبورت_جلب_هيديرس` | `peasant.client.transport_tornado.TornadoTransport.get_headers` | دالة |
| `بيسانت_كلينت_ترانسبورت_تورنادو_تورنادو_ترانسبورت_خيارات` | `peasant.client.transport_tornado.TornadoTransport.options` | دالة |
| `بيسانت_كلينت_ترانسبورت_تورنادو_تورنادو_ترانسبورت_رأس` | `peasant.client.transport_tornado.TornadoTransport.head` | دالة |
| `بيسانت_كلينت_ترانسبورت_تورنادو_جلب_تورنادو_ريكويست` | `peasant.client.transport_tornado.get_tornado_request` | دالة |
| `بيسانت_كلينت_ترانسبورت_ريكويستس_ريكويستس_ترانسبورت` | `peasant.client.transport_requests.RequestsTransport` | دالة |
| `بيسانت_كلينت_ترانسبورت_ريكويستس_ريكويستس_ترانسبورت_احذف` | `peasant.client.transport_requests.RequestsTransport.delete` | دالة |
| `بيسانت_كلينت_ترانسبورت_ريكويستس_ريكويستس_ترانسبورت_باتش` | `peasant.client.transport_requests.RequestsTransport.patch` | دالة |
| `بيسانت_كلينت_ترانسبورت_ريكويستس_ريكويستس_ترانسبورت_بوت` | `peasant.client.transport_requests.RequestsTransport.put` | دالة |
| `بيسانت_كلينت_ترانسبورت_ريكويستس_ريكويستس_ترانسبورت_بوست` | `peasant.client.transport_requests.RequestsTransport.post` | دالة |
| `بيسانت_كلينت_ترانسبورت_ريكويستس_ريكويستس_ترانسبورت_جلب` | `peasant.client.transport_requests.RequestsTransport.get` | دالة |
| `بيسانت_كلينت_ترانسبورت_ريكويستس_ريكويستس_ترانسبورت_جلب_هيديرس` | `peasant.client.transport_requests.RequestsTransport.get_headers` | دالة |
| `بيسانت_كلينت_ترانسبورت_ريكويستس_ريكويستس_ترانسبورت_خيارات` | `peasant.client.transport_requests.RequestsTransport.options` | دالة |
| `بيسانت_كلينت_ترانسبورت_ريكويستس_ريكويستس_ترانسبورت_رأس` | `peasant.client.transport_requests.RequestsTransport.head` | دالة |
| `بيسانت_كلينت_ترانسبورت_فيكس_ادريس` | `peasant.client.transport.fix_address` | دالة |
| `بيسانت_كلينت_ترانسبورت_كونكات_ورل` | `peasant.client.transport.concat_url` | دالة |
| `بيسانت_سيكوريتي_رسا_مينيموم_KEY_SIZE` | `peasant.security.rsa.MINIMUM_KEY_SIZE` | ثابت |
| `بيسانت_سيكوريتي_كيرينج_مينيموم_KEY_SIZE` | `peasant.security.keyring.MINIMUM_KEY_SIZE` | ثابت |
| `بيسانت_كلينت_ترانسبورت_تورنادو_ميثود_GET` | `peasant.client.transport_tornado.METHOD_GET` | ثابت |
| `بيسانت_كلينت_ترانسبورت_تورنادو_ميثود_HEAD` | `peasant.client.transport_tornado.METHOD_HEAD` | ثابت |
| `بيسانت_كلينت_ترانسبورت_تورنادو_ميثود_PATCH` | `peasant.client.transport_tornado.METHOD_PATCH` | ثابت |
| `بيسانت_كلينت_ترانسبورت_تورنادو_ميثود_POST` | `peasant.client.transport_tornado.METHOD_POST` | ثابت |
| `بيسانت_كلينت_ترانسبورت_تورنادو_ميثود_PUT` | `peasant.client.transport_tornado.METHOD_PUT` | ثابت |
| `بيسانت_كلينت_ترانسبورت_تورنادو_ميثود_احذف` | `peasant.client.transport_tornado.METHOD_DELETE` | ثابت |
| `بيسانت_كلينت_ترانسبورت_تورنادو_ميثود_خيارات` | `peasant.client.transport_tornado.METHOD_OPTIONS` | ثابت |
| `بيسانت_كلينت_ترانسبورت_ريكويستس_ميثود_GET` | `peasant.client.transport_requests.METHOD_GET` | ثابت |
| `بيسانت_كلينت_ترانسبورت_ريكويستس_ميثود_HEAD` | `peasant.client.transport_requests.METHOD_HEAD` | ثابت |
| `بيسانت_كلينت_ترانسبورت_ريكويستس_ميثود_PATCH` | `peasant.client.transport_requests.METHOD_PATCH` | ثابت |
| `بيسانت_كلينت_ترانسبورت_ريكويستس_ميثود_POST` | `peasant.client.transport_requests.METHOD_POST` | ثابت |
| `بيسانت_كلينت_ترانسبورت_ريكويستس_ميثود_PUT` | `peasant.client.transport_requests.METHOD_PUT` | ثابت |
| `بيسانت_كلينت_ترانسبورت_ريكويستس_ميثود_احذف` | `peasant.client.transport_requests.METHOD_DELETE` | ثابت |
| `بيسانت_كلينت_ترانسبورت_ريكويستس_ميثود_خيارات` | `peasant.client.transport_requests.METHOD_OPTIONS` | ثابت |
| `بيسانت_كلينت_ترانسبورت_ميثود_GET` | `peasant.client.transport.METHOD_GET` | ثابت |
| `بيسانت_كلينت_ترانسبورت_ميثود_HEAD` | `peasant.client.transport.METHOD_HEAD` | ثابت |
| `بيسانت_كلينت_ترانسبورت_ميثود_PATCH` | `peasant.client.transport.METHOD_PATCH` | ثابت |
| `بيسانت_كلينت_ترانسبورت_ميثود_POST` | `peasant.client.transport.METHOD_POST` | ثابت |
| `بيسانت_كلينت_ترانسبورت_ميثود_PUT` | `peasant.client.transport.METHOD_PUT` | ثابت |
| `بيسانت_كلينت_ترانسبورت_ميثود_احذف` | `peasant.client.transport.METHOD_DELETE` | ثابت |
| `بيسانت_كلينت_ترانسبورت_ميثود_خيارات` | `peasant.client.transport.METHOD_OPTIONS` | ثابت |

Last updated: 2026-12-04

# مكتبة aiosmtpd للغة APL

مكتبة aiosmtpd للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aiosmtpd`.

## التثبيت

```
عمار مكتبة تحميل aiosmtpd
```

أو من داخل مشروعك:

```apl
استورد aiosmtpd
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aiosmtpd`، فلازم تكون متسطبة:

```
pip install aiosmtpd
```

## الكلمات اللي بتضيفها

**140 عنصراً عربياً** (الدوال: 113، الثوابت: 27).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يوسمتبد_بروكسي_بروتوكول_AF` | `aiosmtpd.proxy_protocol.AF` | دالة |
| `يوسمتبد_بروكسي_بروتوكول_PROTO` | `aiosmtpd.proxy_protocol.PROTO` | دالة |
| `يوسمتبد_بروكسي_بروتوكول_V2_CMD` | `aiosmtpd.proxy_protocol.V2_CMD` | دالة |
| `يوسمتبد_بروكسي_بروتوكول_اسينك_ريدير` | `aiosmtpd.proxy_protocol.AsyncReader` | دالة |
| `يوسمتبد_بروكسي_بروتوكول_اسينك_ريدير_اقرأ` | `aiosmtpd.proxy_protocol.AsyncReader.read` | دالة |
| `يوسمتبد_بروكسي_بروتوكول_اسينك_ريدير_ريدونتيل` | `aiosmtpd.proxy_protocol.AsyncReader.readuntil` | دالة |
| `يوسمتبد_بروكسي_بروتوكول_اسينك_ريدير_ريديكساكتلي` | `aiosmtpd.proxy_protocol.AsyncReader.readexactly` | دالة |
| `يوسمتبد_بروكسي_بروتوكول_بروكسي_TLV` | `aiosmtpd.proxy_protocol.ProxyTLV` | دالة |
| `يوسمتبد_بروكسي_بروتوكول_بروكسي_TLV_اسم_إلى_نوم` | `aiosmtpd.proxy_protocol.ProxyTLV.name_to_num` | دالة |
| `يوسمتبد_بروكسي_بروتوكول_بروكسي_TLV_بارس` | `aiosmtpd.proxy_protocol.ProxyTLV.parse` | دالة |
| `يوسمتبد_بروكسي_بروتوكول_بروكسي_TLV_سام_اتريبس` | `aiosmtpd.proxy_protocol.ProxyTLV.same_attribs` | دالة |
| `يوسمتبد_بروكسي_بروتوكول_بروكسي_TLV_فروم_راو` | `aiosmtpd.proxy_protocol.ProxyTLV.from_raw` | دالة |
| `يوسمتبد_بروكسي_بروتوكول_بروكسي_بيانات` | `aiosmtpd.proxy_protocol.ProxyData` | دالة |
| `يوسمتبد_بروكسي_بروتوكول_بروكسي_بيانات_سام_اتريبس` | `aiosmtpd.proxy_protocol.ProxyData.same_attribs` | دالة |
| `يوسمتبد_بروكسي_بروتوكول_بروكسي_بيانات_ويث_خطأ` | `aiosmtpd.proxy_protocol.ProxyData.with_error` | دالة |
| `يوسمتبد_بروكسي_بروتوكول_جلب_بروكسي` | `aiosmtpd.proxy_protocol.get_proxy` | دالة |
| `يوسمتبد_بروكسي_بروتوكول_مالفورميد_TLV` | `aiosmtpd.proxy_protocol.MalformedTLV` | دالة |
| `يوسمتبد_بروكسي_بروتوكول_ونكنون_نوع_TLV` | `aiosmtpd.proxy_protocol.UnknownTypeTLV` | دالة |
| `يوسمتبد_سمتب_SMTP` | `aiosmtpd.smtp.SMTP` | دالة |
| `يوسمتبد_سمتب_SMTP_اوث_LOGIN` | `aiosmtpd.smtp.SMTP.auth_LOGIN` | دالة |
| `يوسمتبد_سمتب_SMTP_اوث_PLAIN` | `aiosmtpd.smtp.SMTP.auth_PLAIN` | دالة |
| `يوسمتبد_سمتب_SMTP_بوش` | `aiosmtpd.smtp.SMTP.push` | دالة |
| `يوسمتبد_سمتب_SMTP_تشالينج_اوث` | `aiosmtpd.smtp.SMTP.challenge_auth` | دالة |
| `يوسمتبد_سمتب_SMTP_تشيك_اوث_نيديد` | `aiosmtpd.smtp.SMTP.check_auth_needed` | دالة |
| `يوسمتبد_سمتب_SMTP_تشيك_هيلو_نيديد` | `aiosmtpd.smtp.SMTP.check_helo_needed` | دالة |
| `يوسمتبد_سمتب_SMTP_سمتب_AUTH` | `aiosmtpd.smtp.SMTP.smtp_AUTH` | دالة |
| `يوسمتبد_سمتب_SMTP_سمتب_DATA` | `aiosmtpd.smtp.SMTP.smtp_DATA` | دالة |
| `يوسمتبد_سمتب_SMTP_سمتب_EHLO` | `aiosmtpd.smtp.SMTP.smtp_EHLO` | دالة |
| `يوسمتبد_سمتب_SMTP_سمتب_EXPN` | `aiosmtpd.smtp.SMTP.smtp_EXPN` | دالة |
| `يوسمتبد_سمتب_SMTP_سمتب_HELO` | `aiosmtpd.smtp.SMTP.smtp_HELO` | دالة |
| `يوسمتبد_سمتب_SMTP_سمتب_HELP` | `aiosmtpd.smtp.SMTP.smtp_HELP` | دالة |
| `يوسمتبد_سمتب_SMTP_سمتب_MAIL` | `aiosmtpd.smtp.SMTP.smtp_MAIL` | دالة |
| `يوسمتبد_سمتب_SMTP_سمتب_NOOP` | `aiosmtpd.smtp.SMTP.smtp_NOOP` | دالة |
| `يوسمتبد_سمتب_SMTP_سمتب_QUIT` | `aiosmtpd.smtp.SMTP.smtp_QUIT` | دالة |
| `يوسمتبد_سمتب_SMTP_سمتب_RCPT` | `aiosmtpd.smtp.SMTP.smtp_RCPT` | دالة |
| `يوسمتبد_سمتب_SMTP_سمتب_RSET` | `aiosmtpd.smtp.SMTP.smtp_RSET` | دالة |
| `يوسمتبد_سمتب_SMTP_سمتب_VRFY` | `aiosmtpd.smtp.SMTP.smtp_VRFY` | دالة |
| `يوسمتبد_سمتب_SMTP_سمتب_ستارتلس` | `aiosmtpd.smtp.SMTP.smtp_STARTTLS` | دالة |
| `يوسمتبد_سمتب_SMTP_كونيكتيون_لوست` | `aiosmtpd.smtp.SMTP.connection_lost` | دالة |
| `يوسمتبد_سمتب_SMTP_كونيكتيون_ماد` | `aiosmtpd.smtp.SMTP.connection_made` | دالة |
| `يوسمتبد_سمتب_SMTP_هاندل_استثناء` | `aiosmtpd.smtp.SMTP.handle_exception` | دالة |
| `يوسمتبد_سمتب_SMTP_يوف_ريسيفيد` | `aiosmtpd.smtp.SMTP.eof_received` | دالة |
| `يوسمتبد_سمتب_TLS_سيتوب_استثناء` | `aiosmtpd.smtp.TLSSetupException` | دالة |
| `يوسمتبد_سمتب_اوث_ميتشانيسم` | `aiosmtpd.smtp.auth_mechanism` | دالة |
| `يوسمتبد_سمتب_اوث_نتيجة` | `aiosmtpd.smtp.AuthResult` | دالة |
| `يوسمتبد_سمتب_سانيتيز` | `aiosmtpd.smtp.sanitize` | دالة |
| `يوسمتبد_سمتب_سانيتيزيد_سجل` | `aiosmtpd.smtp.sanitized_log` | دالة |
| `يوسمتبد_سمتب_سيسيون` | `aiosmtpd.smtp.Session` | دالة |
| `يوسمتبد_سمتب_سينتاكس` | `aiosmtpd.smtp.syntax` | دالة |
| `يوسمتبد_سمتب_لوجين_باسورد` | `aiosmtpd.smtp.LoginPassword` | دالة |
| `يوسمتبد_سمتب_لوجين_دائماً_فيل` | `aiosmtpd.smtp.login_always_fail` | دالة |
| `يوسمتبد_سمتب_ماك_لوب` | `aiosmtpd.smtp.make_loop` | دالة |
| `يوسمتبد_سمتب_هل_صحيح` | `aiosmtpd.smtp.is_int` | دالة |
| `يوسمتبد_سمتب_ينفيلوب` | `aiosmtpd.smtp.Envelope` | دالة |
| `يوسمتبد_قا_تيست_0_باكاجينج_تيست_فيرسيون` | `aiosmtpd.qa.test_0packaging.TestVersion` | دالة |
| `يوسمتبد_قا_تيست_0_باكاجينج_تيست_فيرسيون_تيست_بيب_440` | `aiosmtpd.qa.test_0packaging.TestVersion.test_pep440` | دالة |
| `يوسمتبد_قا_تيست_0_باكاجينج_تيست_فيرسيون_تيست_جي_ماستير` | `aiosmtpd.qa.test_0packaging.TestVersion.test_ge_master` | دالة |
| `يوسمتبد_قا_تيست_0_باكاجينج_تيست_نيوس` | `aiosmtpd.qa.test_0packaging.TestNews` | دالة |
| `يوسمتبد_قا_تيست_0_باكاجينج_تيست_نيوس_تيست_NEWS_فيرسيون` | `aiosmtpd.qa.test_0packaging.TestNews.test_NEWS_version` | دالة |
| `يوسمتبد_قا_تيست_0_باكاجينج_تيست_نيوس_تيست_ريليس_تاريخ` | `aiosmtpd.qa.test_0packaging.TestNews.test_release_date` | دالة |
| `يوسمتبد_قا_تيست_1_تيستسويت_تيست_ستاتوس_كوديس` | `aiosmtpd.qa.test_1testsuite.TestStatusCodes` | دالة |
| `يوسمتبد_قا_تيست_1_تيستسويت_تيست_ستاتوس_كوديس_تيست_كوماندس` | `aiosmtpd.qa.test_1testsuite.TestStatusCodes.test_commands` | دالة |
| `يوسمتبد_قا_تيست_1_تيستسويت_تيست_ستاتوس_كوديس_تيست_ناميفال` | `aiosmtpd.qa.test_1testsuite.TestStatusCodes.test_nameval` | دالة |
| `يوسمتبد_قا_تيست_1_تيستسويت_تيست_ستاتوس_كوديس_تيست_يليمتيب` | `aiosmtpd.qa.test_1testsuite.TestStatusCodes.test_elemtype` | دالة |
| `يوسمتبد_قا_تيست_1_تيستسويت_تيست_ستاتوس_كوديس_تيست_ينهانسيد` | `aiosmtpd.qa.test_1testsuite.TestStatusCodes.test_enhanced` | دالة |
| `يوسمتبد_قا_تيست_1_تيستسويت_تيست_هارنيس` | `aiosmtpd.qa.test_1testsuite.TestHarness` | دالة |
| `يوسمتبد_قا_تيست_1_تيستسويت_تيست_هارنيس_تيست_فقدن_مخزّن` | `aiosmtpd.qa.test_1testsuite.TestHarness.test_fqdn_cached` | دالة |
| `يوسمتبد_كونترولير_IP6_IS` | `aiosmtpd.controller.IP6_IS` | دالة |
| `يوسمتبد_كونترولير_أساس_ثريديد_كونترولير` | `aiosmtpd.controller.BaseThreadedController` | دالة |
| `يوسمتبد_كونترولير_أساس_ثريديد_كونترولير_إيقاف` | `aiosmtpd.controller.BaseThreadedController.stop` | دالة |
| `يوسمتبد_كونترولير_أساس_ثريديد_كونترولير_بدء` | `aiosmtpd.controller.BaseThreadedController.start` | دالة |
| `يوسمتبد_كونترولير_أساس_كونترولير` | `aiosmtpd.controller.BaseController` | دالة |
| `يوسمتبد_كونترولير_أساس_كونترولير_فاكتوري` | `aiosmtpd.controller.BaseController.factory` | دالة |
| `يوسمتبد_كونترولير_أساس_كونترولير_كانسيل_تاسكس` | `aiosmtpd.controller.BaseController.cancel_tasks` | دالة |
| `يوسمتبد_كونترولير_أساس_ونثريديد_كونترولير` | `aiosmtpd.controller.BaseUnthreadedController` | دالة |
| `يوسمتبد_كونترولير_أساس_ونثريديد_كونترولير_بداية` | `aiosmtpd.controller.BaseUnthreadedController.begin` | دالة |
| `يوسمتبد_كونترولير_أساس_ونثريديد_كونترولير_فيناليز` | `aiosmtpd.controller.BaseUnthreadedController.finalize` | دالة |
| `يوسمتبد_كونترولير_أساس_ونثريديد_كونترولير_نهاية` | `aiosmtpd.controller.BaseUnthreadedController.end` | دالة |
| `يوسمتبد_كونترولير_جلب_لوكالهوست` | `aiosmtpd.controller.get_localhost` | دالة |
| `يوسمتبد_كونترولير_كونترولير` | `aiosmtpd.controller.Controller` | دالة |
| `يوسمتبد_كونترولير_ونثريديد_كونترولير` | `aiosmtpd.controller.UnthreadedController` | دالة |
| `يوسمتبد_كونترولير_ونيكس_سوكيت_كونترولير` | `aiosmtpd.controller.UnixSocketController` | دالة |
| `يوسمتبد_كونترولير_ونيكس_سوكيت_ميكسين` | `aiosmtpd.controller.UnixSocketMixin` | دالة |
| `يوسمتبد_كونترولير_ونيكس_سوكيت_ونثريديد_كونترولير` | `aiosmtpd.controller.UnixSocketUnthreadedController` | دالة |
| `يوسمتبد_كونترولير_ينيت_ميكسين` | `aiosmtpd.controller.InetMixin` | دالة |
| `يوسمتبد_لمتب_LMTP` | `aiosmtpd.lmtp.LMTP` | دالة |
| `يوسمتبد_لمتب_LMTP_سمتب_EHLO` | `aiosmtpd.lmtp.LMTP.smtp_EHLO` | دالة |
| `يوسمتبد_لمتب_LMTP_سمتب_HELO` | `aiosmtpd.lmtp.LMTP.smtp_HELO` | دالة |
| `يوسمتبد_لمتب_LMTP_سمتب_LHLO` | `aiosmtpd.lmtp.LMTP.smtp_LHLO` | دالة |
| `يوسمتبد_مين_بارسيرجس` | `aiosmtpd.main.parseargs` | دالة |
| `يوسمتبد_مين_مين` | `aiosmtpd.main.main` | دالة |
| `يوسمتبد_هاندليرس_اسينك_ميساج` | `aiosmtpd.handlers.AsyncMessage` | دالة |
| `يوسمتبد_هاندليرس_اسينك_ميساج_هاندل_DATA` | `aiosmtpd.handlers.AsyncMessage.handle_DATA` | دالة |
| `يوسمتبد_هاندليرس_اسينك_ميساج_هاندل_ميساج` | `aiosmtpd.handlers.AsyncMessage.handle_message` | دالة |
| `يوسمتبد_هاندليرس_بروكسي` | `aiosmtpd.handlers.Proxy` | دالة |
| `يوسمتبد_هاندليرس_بروكسي_هاندل_DATA` | `aiosmtpd.handlers.Proxy.handle_DATA` | دالة |
| `يوسمتبد_هاندليرس_ديبوجينج` | `aiosmtpd.handlers.Debugging` | دالة |
| `يوسمتبد_هاندليرس_ديبوجينج_فروم_كلي` | `aiosmtpd.handlers.Debugging.from_cli` | دالة |
| `يوسمتبد_هاندليرس_ديبوجينج_هاندل_DATA` | `aiosmtpd.handlers.Debugging.handle_DATA` | دالة |
| `يوسمتبد_هاندليرس_سينك` | `aiosmtpd.handlers.Sink` | دالة |
| `يوسمتبد_هاندليرس_سينك_فروم_كلي` | `aiosmtpd.handlers.Sink.from_cli` | دالة |
| `يوسمتبد_هاندليرس_ميساج` | `aiosmtpd.handlers.Message` | دالة |
| `يوسمتبد_هاندليرس_ميساج_أساس` | `aiosmtpd.handlers.MessageBase` | دالة |
| `يوسمتبد_هاندليرس_ميساج_أساس_بريبار_ميساج` | `aiosmtpd.handlers.MessageBase.prepare_message` | دالة |
| `يوسمتبد_هاندليرس_ميساج_أساس_هاندل_DATA` | `aiosmtpd.handlers.MessageBase.handle_DATA` | دالة |
| `يوسمتبد_هاندليرس_ميساج_فروم_بايتات` | `aiosmtpd.handlers.message_from_bytes` | دالة |
| `يوسمتبد_هاندليرس_ميساج_فروم_نص` | `aiosmtpd.handlers.message_from_string` | دالة |
| `يوسمتبد_هاندليرس_ميساج_هاندل_DATA` | `aiosmtpd.handlers.Message.handle_DATA` | دالة |
| `يوسمتبد_هاندليرس_ميساج_هاندل_ميساج` | `aiosmtpd.handlers.Message.handle_message` | دالة |
| `يوسمتبد_هاندليرس_ميلبوكس` | `aiosmtpd.handlers.Mailbox` | دالة |
| `يوسمتبد_هاندليرس_ميلبوكس_ريسيت` | `aiosmtpd.handlers.Mailbox.reset` | دالة |
| `يوسمتبد_هاندليرس_ميلبوكس_فروم_كلي` | `aiosmtpd.handlers.Mailbox.from_cli` | دالة |
| `يوسمتبد_هاندليرس_ميلبوكس_هاندل_ميساج` | `aiosmtpd.handlers.Mailbox.handle_message` | دالة |
| `يوسمتبد_بروكسي_بروتوكول_AF_INET` | `aiosmtpd.proxy_protocol.AF.INET` | ثابت |
| `يوسمتبد_بروكسي_بروتوكول_AF_INET6` | `aiosmtpd.proxy_protocol.AF.INET6` | ثابت |
| `يوسمتبد_بروكسي_بروتوكول_AF_UNIX` | `aiosmtpd.proxy_protocol.AF.UNIX` | ثابت |
| `يوسمتبد_بروكسي_بروتوكول_AF_ونسبيك` | `aiosmtpd.proxy_protocol.AF.UNSPEC` | ثابت |
| `يوسمتبد_بروكسي_بروتوكول_PROTO_DGRAM` | `aiosmtpd.proxy_protocol.PROTO.DGRAM` | ثابت |
| `يوسمتبد_بروكسي_بروتوكول_PROTO_تدفق` | `aiosmtpd.proxy_protocol.PROTO.STREAM` | ثابت |
| `يوسمتبد_بروكسي_بروتوكول_PROTO_ونسبيك` | `aiosmtpd.proxy_protocol.PROTO.UNSPEC` | ثابت |
| `يوسمتبد_بروكسي_بروتوكول_V2_CMD_LOCAL` | `aiosmtpd.proxy_protocol.V2_CMD.LOCAL` | ثابت |
| `يوسمتبد_بروكسي_بروتوكول_V2_CMD_PROXY` | `aiosmtpd.proxy_protocol.V2_CMD.PROXY` | ثابت |
| `يوسمتبد_بروكسي_بروتوكول_V2_سيجناتور` | `aiosmtpd.proxy_protocol.V2_SIGNATURE` | ثابت |
| `يوسمتبد_سمتب_BOGUS_LIMIT` | `aiosmtpd.smtp.BOGUS_LIMIT` | ثابت |
| `يوسمتبد_سمتب_CALL_LIMIT_افتراضي` | `aiosmtpd.smtp.CALL_LIMIT_DEFAULT` | ثابت |
| `يوسمتبد_سمتب_DATA_SIZE_افتراضي` | `aiosmtpd.smtp.DATA_SIZE_DEFAULT` | ثابت |
| `يوسمتبد_سمتب_يمبتيبيتيس` | `aiosmtpd.smtp.EMPTYBYTES` | ثابت |
| `يوسمتبد_قا_تيست_1_تيستسويت_ينفورك_ينهانسيد_ستاتوس_CODES` | `aiosmtpd.qa.test_1testsuite.ENFORCE_ENHANCED_STATUS_CODES` | ثابت |
| `يوسمتبد_كونترولير_AF_INET6` | `aiosmtpd.controller.AF_INET6` | ثابت |
| `يوسمتبد_كونترولير_AF_UNIX` | `aiosmtpd.controller.AF_UNIX` | ثابت |
| `يوسمتبد_كونترولير_SOCK_تدفق` | `aiosmtpd.controller.SOCK_STREAM` | ثابت |
| `يوسمتبد_كونترولير_افتراضي_READY_مهلة` | `aiosmtpd.controller.DEFAULT_READY_TIMEOUT` | ثابت |
| `يوسمتبد_مين_DATA_SIZE_افتراضي` | `aiosmtpd.main.DATA_SIZE_DEFAULT` | ثابت |
| `يوسمتبد_مين_افتراضي_CLASS` | `aiosmtpd.main.DEFAULT_CLASS` | ثابت |
| `يوسمتبد_مين_افتراضي_HOST` | `aiosmtpd.main.DEFAULT_HOST` | ثابت |
| `يوسمتبد_مين_افتراضي_PORT` | `aiosmtpd.main.DEFAULT_PORT` | ثابت |
| `يوسمتبد_مين_بروجرام` | `aiosmtpd.main.PROGRAM` | ثابت |
| `يوسمتبد_هاندليرس_CRLF` | `aiosmtpd.handlers.CRLF` | ثابت |
| `يوسمتبد_هاندليرس_كوماسباك` | `aiosmtpd.handlers.COMMASPACE` | ثابت |
| `يوسمتبد_هاندليرس_يمبتيبيتيس` | `aiosmtpd.handlers.EMPTYBYTES` | ثابت |

"""مولّد تلقائياً — مكتبة aiosmtpd لـ APL.

مكتبة aiosmtpd للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiosmtpd، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOSMTPD_FUNCS = {
    "يوسمتبد_بروكسي_بروتوكول_AF": "aiosmtpd.proxy_protocol.AF",
    "يوسمتبد_بروكسي_بروتوكول_PROTO": "aiosmtpd.proxy_protocol.PROTO",
    "يوسمتبد_بروكسي_بروتوكول_V2_CMD": "aiosmtpd.proxy_protocol.V2_CMD",
    "يوسمتبد_بروكسي_بروتوكول_اسينك_ريدير": "aiosmtpd.proxy_protocol.AsyncReader",
    "يوسمتبد_بروكسي_بروتوكول_اسينك_ريدير_اقرأ": "aiosmtpd.proxy_protocol.AsyncReader.read",
    "يوسمتبد_بروكسي_بروتوكول_اسينك_ريدير_ريدونتيل": "aiosmtpd.proxy_protocol.AsyncReader.readuntil",
    "يوسمتبد_بروكسي_بروتوكول_اسينك_ريدير_ريديكساكتلي": "aiosmtpd.proxy_protocol.AsyncReader.readexactly",
    "يوسمتبد_بروكسي_بروتوكول_بروكسي_TLV": "aiosmtpd.proxy_protocol.ProxyTLV",
    "يوسمتبد_بروكسي_بروتوكول_بروكسي_TLV_اسم_إلى_نوم": "aiosmtpd.proxy_protocol.ProxyTLV.name_to_num",
    "يوسمتبد_بروكسي_بروتوكول_بروكسي_TLV_بارس": "aiosmtpd.proxy_protocol.ProxyTLV.parse",
    "يوسمتبد_بروكسي_بروتوكول_بروكسي_TLV_سام_اتريبس": "aiosmtpd.proxy_protocol.ProxyTLV.same_attribs",
    "يوسمتبد_بروكسي_بروتوكول_بروكسي_TLV_فروم_راو": "aiosmtpd.proxy_protocol.ProxyTLV.from_raw",
    "يوسمتبد_بروكسي_بروتوكول_بروكسي_بيانات": "aiosmtpd.proxy_protocol.ProxyData",
    "يوسمتبد_بروكسي_بروتوكول_بروكسي_بيانات_سام_اتريبس": "aiosmtpd.proxy_protocol.ProxyData.same_attribs",
    "يوسمتبد_بروكسي_بروتوكول_بروكسي_بيانات_ويث_خطأ": "aiosmtpd.proxy_protocol.ProxyData.with_error",
    "يوسمتبد_بروكسي_بروتوكول_جلب_بروكسي": "aiosmtpd.proxy_protocol.get_proxy",
    "يوسمتبد_بروكسي_بروتوكول_مالفورميد_TLV": "aiosmtpd.proxy_protocol.MalformedTLV",
    "يوسمتبد_بروكسي_بروتوكول_ونكنون_نوع_TLV": "aiosmtpd.proxy_protocol.UnknownTypeTLV",
    "يوسمتبد_سمتب_SMTP": "aiosmtpd.smtp.SMTP",
    "يوسمتبد_سمتب_SMTP_اوث_LOGIN": "aiosmtpd.smtp.SMTP.auth_LOGIN",
    "يوسمتبد_سمتب_SMTP_اوث_PLAIN": "aiosmtpd.smtp.SMTP.auth_PLAIN",
    "يوسمتبد_سمتب_SMTP_بوش": "aiosmtpd.smtp.SMTP.push",
    "يوسمتبد_سمتب_SMTP_تشالينج_اوث": "aiosmtpd.smtp.SMTP.challenge_auth",
    "يوسمتبد_سمتب_SMTP_تشيك_اوث_نيديد": "aiosmtpd.smtp.SMTP.check_auth_needed",
    "يوسمتبد_سمتب_SMTP_تشيك_هيلو_نيديد": "aiosmtpd.smtp.SMTP.check_helo_needed",
    "يوسمتبد_سمتب_SMTP_سمتب_AUTH": "aiosmtpd.smtp.SMTP.smtp_AUTH",
    "يوسمتبد_سمتب_SMTP_سمتب_DATA": "aiosmtpd.smtp.SMTP.smtp_DATA",
    "يوسمتبد_سمتب_SMTP_سمتب_EHLO": "aiosmtpd.smtp.SMTP.smtp_EHLO",
    "يوسمتبد_سمتب_SMTP_سمتب_EXPN": "aiosmtpd.smtp.SMTP.smtp_EXPN",
    "يوسمتبد_سمتب_SMTP_سمتب_HELO": "aiosmtpd.smtp.SMTP.smtp_HELO",
    "يوسمتبد_سمتب_SMTP_سمتب_HELP": "aiosmtpd.smtp.SMTP.smtp_HELP",
    "يوسمتبد_سمتب_SMTP_سمتب_MAIL": "aiosmtpd.smtp.SMTP.smtp_MAIL",
    "يوسمتبد_سمتب_SMTP_سمتب_NOOP": "aiosmtpd.smtp.SMTP.smtp_NOOP",
    "يوسمتبد_سمتب_SMTP_سمتب_QUIT": "aiosmtpd.smtp.SMTP.smtp_QUIT",
    "يوسمتبد_سمتب_SMTP_سمتب_RCPT": "aiosmtpd.smtp.SMTP.smtp_RCPT",
    "يوسمتبد_سمتب_SMTP_سمتب_RSET": "aiosmtpd.smtp.SMTP.smtp_RSET",
    "يوسمتبد_سمتب_SMTP_سمتب_VRFY": "aiosmtpd.smtp.SMTP.smtp_VRFY",
    "يوسمتبد_سمتب_SMTP_سمتب_ستارتلس": "aiosmtpd.smtp.SMTP.smtp_STARTTLS",
    "يوسمتبد_سمتب_SMTP_كونيكتيون_لوست": "aiosmtpd.smtp.SMTP.connection_lost",
    "يوسمتبد_سمتب_SMTP_كونيكتيون_ماد": "aiosmtpd.smtp.SMTP.connection_made",
    "يوسمتبد_سمتب_SMTP_هاندل_استثناء": "aiosmtpd.smtp.SMTP.handle_exception",
    "يوسمتبد_سمتب_SMTP_يوف_ريسيفيد": "aiosmtpd.smtp.SMTP.eof_received",
    "يوسمتبد_سمتب_TLS_سيتوب_استثناء": "aiosmtpd.smtp.TLSSetupException",
    "يوسمتبد_سمتب_اوث_ميتشانيسم": "aiosmtpd.smtp.auth_mechanism",
    "يوسمتبد_سمتب_اوث_نتيجة": "aiosmtpd.smtp.AuthResult",
    "يوسمتبد_سمتب_سانيتيز": "aiosmtpd.smtp.sanitize",
    "يوسمتبد_سمتب_سانيتيزيد_سجل": "aiosmtpd.smtp.sanitized_log",
    "يوسمتبد_سمتب_سيسيون": "aiosmtpd.smtp.Session",
    "يوسمتبد_سمتب_سينتاكس": "aiosmtpd.smtp.syntax",
    "يوسمتبد_سمتب_لوجين_باسورد": "aiosmtpd.smtp.LoginPassword",
    "يوسمتبد_سمتب_لوجين_دائماً_فيل": "aiosmtpd.smtp.login_always_fail",
    "يوسمتبد_سمتب_ماك_لوب": "aiosmtpd.smtp.make_loop",
    "يوسمتبد_سمتب_هل_صحيح": "aiosmtpd.smtp.is_int",
    "يوسمتبد_سمتب_ينفيلوب": "aiosmtpd.smtp.Envelope",
    "يوسمتبد_قا_تيست_0_باكاجينج_تيست_فيرسيون": "aiosmtpd.qa.test_0packaging.TestVersion",
    "يوسمتبد_قا_تيست_0_باكاجينج_تيست_فيرسيون_تيست_بيب_440": "aiosmtpd.qa.test_0packaging.TestVersion.test_pep440",
    "يوسمتبد_قا_تيست_0_باكاجينج_تيست_فيرسيون_تيست_جي_ماستير": "aiosmtpd.qa.test_0packaging.TestVersion.test_ge_master",
    "يوسمتبد_قا_تيست_0_باكاجينج_تيست_نيوس": "aiosmtpd.qa.test_0packaging.TestNews",
    "يوسمتبد_قا_تيست_0_باكاجينج_تيست_نيوس_تيست_NEWS_فيرسيون": "aiosmtpd.qa.test_0packaging.TestNews.test_NEWS_version",
    "يوسمتبد_قا_تيست_0_باكاجينج_تيست_نيوس_تيست_ريليس_تاريخ": "aiosmtpd.qa.test_0packaging.TestNews.test_release_date",
    "يوسمتبد_قا_تيست_1_تيستسويت_تيست_ستاتوس_كوديس": "aiosmtpd.qa.test_1testsuite.TestStatusCodes",
    "يوسمتبد_قا_تيست_1_تيستسويت_تيست_ستاتوس_كوديس_تيست_كوماندس": "aiosmtpd.qa.test_1testsuite.TestStatusCodes.test_commands",
    "يوسمتبد_قا_تيست_1_تيستسويت_تيست_ستاتوس_كوديس_تيست_ناميفال": "aiosmtpd.qa.test_1testsuite.TestStatusCodes.test_nameval",
    "يوسمتبد_قا_تيست_1_تيستسويت_تيست_ستاتوس_كوديس_تيست_يليمتيب": "aiosmtpd.qa.test_1testsuite.TestStatusCodes.test_elemtype",
    "يوسمتبد_قا_تيست_1_تيستسويت_تيست_ستاتوس_كوديس_تيست_ينهانسيد": "aiosmtpd.qa.test_1testsuite.TestStatusCodes.test_enhanced",
    "يوسمتبد_قا_تيست_1_تيستسويت_تيست_هارنيس": "aiosmtpd.qa.test_1testsuite.TestHarness",
    "يوسمتبد_قا_تيست_1_تيستسويت_تيست_هارنيس_تيست_فقدن_مخزّن": "aiosmtpd.qa.test_1testsuite.TestHarness.test_fqdn_cached",
    "يوسمتبد_كونترولير_IP6_IS": "aiosmtpd.controller.IP6_IS",
    "يوسمتبد_كونترولير_أساس_ثريديد_كونترولير": "aiosmtpd.controller.BaseThreadedController",
    "يوسمتبد_كونترولير_أساس_ثريديد_كونترولير_إيقاف": "aiosmtpd.controller.BaseThreadedController.stop",
    "يوسمتبد_كونترولير_أساس_ثريديد_كونترولير_بدء": "aiosmtpd.controller.BaseThreadedController.start",
    "يوسمتبد_كونترولير_أساس_كونترولير": "aiosmtpd.controller.BaseController",
    "يوسمتبد_كونترولير_أساس_كونترولير_فاكتوري": "aiosmtpd.controller.BaseController.factory",
    "يوسمتبد_كونترولير_أساس_كونترولير_كانسيل_تاسكس": "aiosmtpd.controller.BaseController.cancel_tasks",
    "يوسمتبد_كونترولير_أساس_ونثريديد_كونترولير": "aiosmtpd.controller.BaseUnthreadedController",
    "يوسمتبد_كونترولير_أساس_ونثريديد_كونترولير_بداية": "aiosmtpd.controller.BaseUnthreadedController.begin",
    "يوسمتبد_كونترولير_أساس_ونثريديد_كونترولير_فيناليز": "aiosmtpd.controller.BaseUnthreadedController.finalize",
    "يوسمتبد_كونترولير_أساس_ونثريديد_كونترولير_نهاية": "aiosmtpd.controller.BaseUnthreadedController.end",
    "يوسمتبد_كونترولير_جلب_لوكالهوست": "aiosmtpd.controller.get_localhost",
    "يوسمتبد_كونترولير_كونترولير": "aiosmtpd.controller.Controller",
    "يوسمتبد_كونترولير_ونثريديد_كونترولير": "aiosmtpd.controller.UnthreadedController",
    "يوسمتبد_كونترولير_ونيكس_سوكيت_كونترولير": "aiosmtpd.controller.UnixSocketController",
    "يوسمتبد_كونترولير_ونيكس_سوكيت_ميكسين": "aiosmtpd.controller.UnixSocketMixin",
    "يوسمتبد_كونترولير_ونيكس_سوكيت_ونثريديد_كونترولير": "aiosmtpd.controller.UnixSocketUnthreadedController",
    "يوسمتبد_كونترولير_ينيت_ميكسين": "aiosmtpd.controller.InetMixin",
    "يوسمتبد_لمتب_LMTP": "aiosmtpd.lmtp.LMTP",
    "يوسمتبد_لمتب_LMTP_سمتب_EHLO": "aiosmtpd.lmtp.LMTP.smtp_EHLO",
    "يوسمتبد_لمتب_LMTP_سمتب_HELO": "aiosmtpd.lmtp.LMTP.smtp_HELO",
    "يوسمتبد_لمتب_LMTP_سمتب_LHLO": "aiosmtpd.lmtp.LMTP.smtp_LHLO",
    "يوسمتبد_مين_بارسيرجس": "aiosmtpd.main.parseargs",
    "يوسمتبد_مين_مين": "aiosmtpd.main.main",
    "يوسمتبد_هاندليرس_اسينك_ميساج": "aiosmtpd.handlers.AsyncMessage",
    "يوسمتبد_هاندليرس_اسينك_ميساج_هاندل_DATA": "aiosmtpd.handlers.AsyncMessage.handle_DATA",
    "يوسمتبد_هاندليرس_اسينك_ميساج_هاندل_ميساج": "aiosmtpd.handlers.AsyncMessage.handle_message",
    "يوسمتبد_هاندليرس_بروكسي": "aiosmtpd.handlers.Proxy",
    "يوسمتبد_هاندليرس_بروكسي_هاندل_DATA": "aiosmtpd.handlers.Proxy.handle_DATA",
    "يوسمتبد_هاندليرس_ديبوجينج": "aiosmtpd.handlers.Debugging",
    "يوسمتبد_هاندليرس_ديبوجينج_فروم_كلي": "aiosmtpd.handlers.Debugging.from_cli",
    "يوسمتبد_هاندليرس_ديبوجينج_هاندل_DATA": "aiosmtpd.handlers.Debugging.handle_DATA",
    "يوسمتبد_هاندليرس_سينك": "aiosmtpd.handlers.Sink",
    "يوسمتبد_هاندليرس_سينك_فروم_كلي": "aiosmtpd.handlers.Sink.from_cli",
    "يوسمتبد_هاندليرس_ميساج": "aiosmtpd.handlers.Message",
    "يوسمتبد_هاندليرس_ميساج_أساس": "aiosmtpd.handlers.MessageBase",
    "يوسمتبد_هاندليرس_ميساج_أساس_بريبار_ميساج": "aiosmtpd.handlers.MessageBase.prepare_message",
    "يوسمتبد_هاندليرس_ميساج_أساس_هاندل_DATA": "aiosmtpd.handlers.MessageBase.handle_DATA",
    "يوسمتبد_هاندليرس_ميساج_فروم_بايتات": "aiosmtpd.handlers.message_from_bytes",
    "يوسمتبد_هاندليرس_ميساج_فروم_نص": "aiosmtpd.handlers.message_from_string",
    "يوسمتبد_هاندليرس_ميساج_هاندل_DATA": "aiosmtpd.handlers.Message.handle_DATA",
    "يوسمتبد_هاندليرس_ميساج_هاندل_ميساج": "aiosmtpd.handlers.Message.handle_message",
    "يوسمتبد_هاندليرس_ميلبوكس": "aiosmtpd.handlers.Mailbox",
    "يوسمتبد_هاندليرس_ميلبوكس_ريسيت": "aiosmtpd.handlers.Mailbox.reset",
    "يوسمتبد_هاندليرس_ميلبوكس_فروم_كلي": "aiosmtpd.handlers.Mailbox.from_cli",
    "يوسمتبد_هاندليرس_ميلبوكس_هاندل_ميساج": "aiosmtpd.handlers.Mailbox.handle_message",
}

AIOSMTPD_CONSTS = {
    "يوسمتبد_بروكسي_بروتوكول_AF_INET": "aiosmtpd.proxy_protocol.AF.INET",
    "يوسمتبد_بروكسي_بروتوكول_AF_INET6": "aiosmtpd.proxy_protocol.AF.INET6",
    "يوسمتبد_بروكسي_بروتوكول_AF_UNIX": "aiosmtpd.proxy_protocol.AF.UNIX",
    "يوسمتبد_بروكسي_بروتوكول_AF_ونسبيك": "aiosmtpd.proxy_protocol.AF.UNSPEC",
    "يوسمتبد_بروكسي_بروتوكول_PROTO_DGRAM": "aiosmtpd.proxy_protocol.PROTO.DGRAM",
    "يوسمتبد_بروكسي_بروتوكول_PROTO_تدفق": "aiosmtpd.proxy_protocol.PROTO.STREAM",
    "يوسمتبد_بروكسي_بروتوكول_PROTO_ونسبيك": "aiosmtpd.proxy_protocol.PROTO.UNSPEC",
    "يوسمتبد_بروكسي_بروتوكول_V2_CMD_LOCAL": "aiosmtpd.proxy_protocol.V2_CMD.LOCAL",
    "يوسمتبد_بروكسي_بروتوكول_V2_CMD_PROXY": "aiosmtpd.proxy_protocol.V2_CMD.PROXY",
    "يوسمتبد_بروكسي_بروتوكول_V2_سيجناتور": "aiosmtpd.proxy_protocol.V2_SIGNATURE",
    "يوسمتبد_سمتب_BOGUS_LIMIT": "aiosmtpd.smtp.BOGUS_LIMIT",
    "يوسمتبد_سمتب_CALL_LIMIT_افتراضي": "aiosmtpd.smtp.CALL_LIMIT_DEFAULT",
    "يوسمتبد_سمتب_DATA_SIZE_افتراضي": "aiosmtpd.smtp.DATA_SIZE_DEFAULT",
    "يوسمتبد_سمتب_يمبتيبيتيس": "aiosmtpd.smtp.EMPTYBYTES",
    "يوسمتبد_قا_تيست_1_تيستسويت_ينفورك_ينهانسيد_ستاتوس_CODES": "aiosmtpd.qa.test_1testsuite.ENFORCE_ENHANCED_STATUS_CODES",
    "يوسمتبد_كونترولير_AF_INET6": "aiosmtpd.controller.AF_INET6",
    "يوسمتبد_كونترولير_AF_UNIX": "aiosmtpd.controller.AF_UNIX",
    "يوسمتبد_كونترولير_SOCK_تدفق": "aiosmtpd.controller.SOCK_STREAM",
    "يوسمتبد_كونترولير_افتراضي_READY_مهلة": "aiosmtpd.controller.DEFAULT_READY_TIMEOUT",
    "يوسمتبد_مين_DATA_SIZE_افتراضي": "aiosmtpd.main.DATA_SIZE_DEFAULT",
    "يوسمتبد_مين_افتراضي_CLASS": "aiosmtpd.main.DEFAULT_CLASS",
    "يوسمتبد_مين_افتراضي_HOST": "aiosmtpd.main.DEFAULT_HOST",
    "يوسمتبد_مين_افتراضي_PORT": "aiosmtpd.main.DEFAULT_PORT",
    "يوسمتبد_مين_بروجرام": "aiosmtpd.main.PROGRAM",
    "يوسمتبد_هاندليرس_CRLF": "aiosmtpd.handlers.CRLF",
    "يوسمتبد_هاندليرس_كوماسباك": "aiosmtpd.handlers.COMMASPACE",
    "يوسمتبد_هاندليرس_يمبتيبيتيس": "aiosmtpd.handlers.EMPTYBYTES",
}

IMPORT_MODULES = ['aiosmtpd', 'aiosmtpd.controller', 'aiosmtpd.handlers', 'aiosmtpd.lmtp', 'aiosmtpd.main', 'aiosmtpd.proxy_protocol', 'aiosmtpd.qa.test_0packaging', 'aiosmtpd.qa.test_1testsuite', 'aiosmtpd.smtp']
IMPORT_CHECK = r"(?<![\w.])(?:aiosmtpd)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOSMTPD_HELP = [
    "# aiosmtpd - مكتبة aiosmtpd للغة APL",
]

_AIOSMTPD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiosmtpd_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOSMTPD_CONSTS:
        return AIOSMTPD_CONSTS[word]
    if word in AIOSMTPD_FUNCS:
        return AIOSMTPD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOSMTPD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOSMTPD_TOKEN.sub(_aiosmtpd_replace, text)

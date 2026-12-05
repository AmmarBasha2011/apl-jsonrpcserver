"""مولّد تلقائياً — مكتبة jsonrpcserver لـ APL.

مكتبة jsonrpcserver للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsonrpcserver، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSONRPCSERVER_FUNCS = {
    "جسونربكسيرفير_اسينك_ديسباتشير_استدعاء": "jsonrpcserver.async_dispatcher.call",
    "جسونربكسيرفير_اسينك_ديسباتشير_ديسباتش_إلى_ريسبونس_بور": "jsonrpcserver.async_dispatcher.dispatch_to_response_pure",
    "جسونربكسيرفير_اسينك_ديسباتشير_ديسباتش_ديسيرياليزيد": "jsonrpcserver.async_dispatcher.dispatch_deserialized",
    "جسونربكسيرفير_اسينك_ديسباتشير_ديسباتش_ريكويست": "jsonrpcserver.async_dispatcher.dispatch_request",
    "جسونربكسيرفير_اسينك_ديسباتشير_ديسباتش_سينجل": "jsonrpcserver.async_dispatcher.dispatch_single",
    "جسونربكسيرفير_اسينك_ديسباتشير_ديسباتش_ميمبير": "jsonrpcserver.async_dispatcher.dispatch_member",
    "جسونربكسيرفير_اسينك_مين_ديسباتش_إلى_جسون": "jsonrpcserver.async_main.dispatch_to_json",
    "جسونربكسيرفير_اسينك_مين_ديسباتش_إلى_ريسبونس": "jsonrpcserver.async_main.dispatch_to_response",
    "جسونربكسيرفير_اسينك_مين_ديسباتش_إلى_سيرياليزابل": "jsonrpcserver.async_main.dispatch_to_serializable",
    "جسونربكسيرفير_ديسباتشير_إلى_ريسبونس": "jsonrpcserver.dispatcher.to_response",
    "جسونربكسيرفير_ديسباتشير_إلى_نتيجة": "jsonrpcserver.dispatcher.to_result",
    "جسونربكسيرفير_ديسباتشير_إنشاء_ريكويست": "jsonrpcserver.dispatcher.create_request",
    "جسونربكسيرفير_ديسباتشير_استثناء_بيانات": "jsonrpcserver.dispatcher.exception_data",
    "جسونربكسيرفير_ديسباتشير_استدعاء": "jsonrpcserver.dispatcher.call",
    "جسونربكسيرفير_ديسباتشير_باتش_تو_لارج_ريسبونس": "jsonrpcserver.dispatcher.BatchTooLargeResponse",
    "جسونربكسيرفير_ديسباتشير_تشيك_أقصى_باتش_حجم": "jsonrpcserver.dispatcher.check_max_batch_size",
    "جسونربكسيرفير_ديسباتشير_جلب_ميثود": "jsonrpcserver.dispatcher.get_method",
    "جسونربكسيرفير_ديسباتشير_ديسباتش_إلى_ريسبونس_بور": "jsonrpcserver.dispatcher.dispatch_to_response_pure",
    "جسونربكسيرفير_ديسباتشير_ديسباتش_ديسيرياليزيد": "jsonrpcserver.dispatcher.dispatch_deserialized",
    "جسونربكسيرفير_ديسباتشير_ديسباتش_ريكويست": "jsonrpcserver.dispatcher.dispatch_request",
    "جسونربكسيرفير_ديسباتشير_ديسباتش_سينجل": "jsonrpcserver.dispatcher.dispatch_single",
    "جسونربكسيرفير_ديسباتشير_ديسباتش_ميمبير": "jsonrpcserver.dispatcher.dispatch_member",
    "جسونربكسيرفير_ديسباتشير_ديسيرياليز_ريكويست": "jsonrpcserver.dispatcher.deserialize_request",
    "جسونربكسيرفير_ديسباتشير_سجل_ينفاليد_نتيجة": "jsonrpcserver.dispatcher.log_invalid_result",
    "جسونربكسيرفير_ديسباتشير_فاليدات_ارجس": "jsonrpcserver.dispatcher.validate_args",
    "جسونربكسيرفير_ديسباتشير_فاليدات_ريكويست": "jsonrpcserver.dispatcher.validate_request",
    "جسونربكسيرفير_ديسباتشير_فاليدات_نتيجة": "jsonrpcserver.dispatcher.validate_result",
    "جسونربكسيرفير_ديسباتشير_ميمبير_يد": "jsonrpcserver.dispatcher.member_id",
    "جسونربكسيرفير_ديسباتشير_نوت_نوتيفيكاتيون": "jsonrpcserver.dispatcher.not_notification",
    "جسونربكسيرفير_ديسباتشير_وارن_يف_وفير_6_0_باتش_حد": "jsonrpcserver.dispatcher.warn_if_over_6_0_batch_limit",
    "جسونربكسيرفير_ديسباتشير_يكستراكت_ارجس": "jsonrpcserver.dispatcher.extract_args",
    "جسونربكسيرفير_ديسباتشير_يكستراكت_قائمة": "jsonrpcserver.dispatcher.extract_list",
    "جسونربكسيرفير_ديسباتشير_يكستراكت_كوارجس": "jsonrpcserver.dispatcher.extract_kwargs",
    "جسونربكسيرفير_ديسباتشير_ينفاليد_نتيجة_خطأ": "jsonrpcserver.dispatcher.InvalidResultError",
    "جسونربكسيرفير_ريسبونس_إلى_خطأ_قاموس": "jsonrpcserver.response.to_error_dict",
    "جسونربكسيرفير_ريسبونس_إلى_سوكسيس_قاموس": "jsonrpcserver.response.to_success_dict",
    "جسونربكسيرفير_ريسبونس_إلى_سيرياليزابل": "jsonrpcserver.response.to_serializable",
    "جسونربكسيرفير_ريسبونس_إلى_سيرياليزابل_واحد": "jsonrpcserver.response.to_serializable_one",
    "جسونربكسيرفير_ريسبونس_إلى_قاموس": "jsonrpcserver.response.to_dict",
    "جسونربكسيرفير_ريسبونس_بارس_خطأ_ريسبونس": "jsonrpcserver.response.ParseErrorResponse",
    "جسونربكسيرفير_ريسبونس_خطأ_ريسبونس": "jsonrpcserver.response.ErrorResponse",
    "جسونربكسيرفير_ريسبونس_سوكسيس_ريسبونس": "jsonrpcserver.response.SuccessResponse",
    "جسونربكسيرفير_ريسبونس_سيرفير_خطأ_ريسبونس": "jsonrpcserver.response.ServerErrorResponse",
    "جسونربكسيرفير_ريسبونس_سيرياليز_خطأ": "jsonrpcserver.response.serialize_error",
    "جسونربكسيرفير_ريسبونس_سيرياليز_سوكسيس": "jsonrpcserver.response.serialize_success",
    "جسونربكسيرفير_ريسبونس_ميثود_نوت_فاوند_ريسبونس": "jsonrpcserver.response.MethodNotFoundResponse",
    "جسونربكسيرفير_ريسبونس_ينفاليد_ريكويست_ريسبونس": "jsonrpcserver.response.InvalidRequestResponse",
    "جسونربكسيرفير_ريكويست_ريكويست": "jsonrpcserver.request.Request",
    "جسونربكسيرفير_سيرفير_ريكويست_هاندلير": "jsonrpcserver.server.RequestHandler",
    "جسونربكسيرفير_سيرفير_ريكويست_هاندلير_دو_POST": "jsonrpcserver.server.RequestHandler.do_POST",
    "جسونربكسيرفير_سيرفير_ريكويست_هاندلير_سجل_ميساج": "jsonrpcserver.server.RequestHandler.log_message",
    "جسونربكسيرفير_سيرفير_سيرف": "jsonrpcserver.server.serve",
    "جسونربكسيرفير_سيرفير_ليستينينج_ميساج": "jsonrpcserver.server.listening_message",
    "جسونربكسيرفير_سينتينيلس_سينتينيل": "jsonrpcserver.sentinels.Sentinel",
    "جسونربكسيرفير_ميثودس_ميثود": "jsonrpcserver.methods.method",
    "جسونربكسيرفير_مين_افتراضي_ديسيرياليزير": "jsonrpcserver.main.default_deserializer",
    "جسونربكسيرفير_مين_افتراضي_سيرياليزير": "jsonrpcserver.main.default_serializer",
    "جسونربكسيرفير_مين_ديسباتش_إلى_جسون": "jsonrpcserver.main.dispatch_to_json",
    "جسونربكسيرفير_مين_ديسباتش_إلى_ريسبونس": "jsonrpcserver.main.dispatch_to_response",
    "جسونربكسيرفير_مين_ديسباتش_إلى_سيرياليزابل": "jsonrpcserver.main.dispatch_to_serializable",
    "جسونربكسيرفير_مين_سيرياليز": "jsonrpcserver.main.serialize",
    "جسونربكسيرفير_مين_سيرياليز_واحد": "jsonrpcserver.main.serialize_one",
    "جسونربكسيرفير_نتيجة_خطأ": "jsonrpcserver.result.Error",
    "جسونربكسيرفير_نتيجة_خطأ_نتيجة": "jsonrpcserver.result.ErrorResult",
    "جسونربكسيرفير_نتيجة_سوكسيس": "jsonrpcserver.result.Success",
    "جسونربكسيرفير_نتيجة_سوكسيس_نتيجة": "jsonrpcserver.result.SuccessResult",
    "جسونربكسيرفير_نتيجة_ميثود_نوت_فاوند_نتيجة": "jsonrpcserver.result.MethodNotFoundResult",
    "جسونربكسيرفير_نتيجة_ينتيرنال_خطأ_نتيجة": "jsonrpcserver.result.InternalErrorResult",
    "جسونربكسيرفير_نتيجة_ينفاليد_بارامس": "jsonrpcserver.result.InvalidParams",
    "جسونربكسيرفير_نتيجة_ينفاليد_بارامس_نتيجة": "jsonrpcserver.result.InvalidParamsResult",
    "جسونربكسيرفير_وتيلس_كومبوس": "jsonrpcserver.utils.compose",
    "جسونربكسيرفير_وتيلس_ماك_قائمة": "jsonrpcserver.utils.make_list",
    "جسونربكسيرفير_وتيلس_وارن_يف_ينفاليد_خطأ": "jsonrpcserver.utils.warn_if_invalid_error",
    "جسونربكسيرفير_وتيلس_ونوراب": "jsonrpcserver.utils.unwrap",
    "جسونربكسيرفير_وتيلس_يدينتيتي": "jsonrpcserver.utils.identity",
    "جسونربكسيرفير_يكسيبتيونس_جسون_ربك_خطأ": "jsonrpcserver.exceptions.JsonRpcError",
}

JSONRPCSERVER_CONSTS = {
    "جسونربكسيرفير_ريسبونس_ERROR_PARSE_ERROR": "jsonrpcserver.response.ERROR_PARSE_ERROR",
    "جسونربكسيرفير_ريسبونس_ERROR_سيرفير_ERROR": "jsonrpcserver.response.ERROR_SERVER_ERROR",
    "جسونربكسيرفير_ريسبونس_ERROR_ميثود_NOT_FOUND": "jsonrpcserver.response.ERROR_METHOD_NOT_FOUND",
    "جسونربكسيرفير_ريسبونس_ERROR_ينفاليد_ريكويست": "jsonrpcserver.response.ERROR_INVALID_REQUEST",
    "جسونربكسيرفير_كوديس_ERROR_PARSE_ERROR": "jsonrpcserver.codes.ERROR_PARSE_ERROR",
    "جسونربكسيرفير_كوديس_ERROR_سيرفير_ERROR": "jsonrpcserver.codes.ERROR_SERVER_ERROR",
    "جسونربكسيرفير_كوديس_ERROR_ميثود_NOT_FOUND": "jsonrpcserver.codes.ERROR_METHOD_NOT_FOUND",
    "جسونربكسيرفير_كوديس_ERROR_ينتيرنال_ERROR": "jsonrpcserver.codes.ERROR_INTERNAL_ERROR",
    "جسونربكسيرفير_كوديس_ERROR_ينفاليد_بارامس": "jsonrpcserver.codes.ERROR_INVALID_PARAMS",
    "جسونربكسيرفير_كوديس_ERROR_ينفاليد_ريكويست": "jsonrpcserver.codes.ERROR_INVALID_REQUEST",
    "جسونربكسيرفير_مين_ERROR_ينتيرنال_ERROR": "jsonrpcserver.main.ERROR_INTERNAL_ERROR",
    "جسونربكسيرفير_نتيجة_ERROR_ميثود_NOT_FOUND": "jsonrpcserver.result.ERROR_METHOD_NOT_FOUND",
    "جسونربكسيرفير_نتيجة_ERROR_ينتيرنال_ERROR": "jsonrpcserver.result.ERROR_INTERNAL_ERROR",
    "جسونربكسيرفير_نتيجة_ERROR_ينفاليد_بارامس": "jsonrpcserver.result.ERROR_INVALID_PARAMS",
}

IMPORT_MODULES = ['jsonrpcserver', 'jsonrpcserver.async_dispatcher', 'jsonrpcserver.async_main', 'jsonrpcserver.codes', 'jsonrpcserver.dispatcher', 'jsonrpcserver.exceptions', 'jsonrpcserver.main', 'jsonrpcserver.methods', 'jsonrpcserver.request', 'jsonrpcserver.response', 'jsonrpcserver.result', 'jsonrpcserver.sentinels', 'jsonrpcserver.server', 'jsonrpcserver.utils']
IMPORT_CHECK = r"(?<![\w.])(?:jsonrpcserver)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSONRPCSERVER_HELP = [
    "# jsonrpcserver - مكتبة jsonrpcserver للغة APL",
]

_JSONRPCSERVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsonrpcserver_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSONRPCSERVER_CONSTS:
        return JSONRPCSERVER_CONSTS[word]
    if word in JSONRPCSERVER_FUNCS:
        return JSONRPCSERVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSONRPCSERVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSONRPCSERVER_TOKEN.sub(_jsonrpcserver_replace, text)

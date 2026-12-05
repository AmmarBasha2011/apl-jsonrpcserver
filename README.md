# مكتبة jsonrpcserver للغة APL

مكتبة jsonrpcserver للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jsonrpcserver`.

## التثبيت

```
عمار مكتبة تحميل jsonrpcserver
```

أو من داخل مشروعك:

```apl
استورد jsonrpcserver
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jsonrpcserver`، فلازم تكون متسطبة:

```
pip install jsonrpcserver
```

## الكلمات اللي بتضيفها

**90 عنصراً عربياً** (الدوال: 76، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جسونربكسيرفير_اسينك_ديسباتشير_استدعاء` | `jsonrpcserver.async_dispatcher.call` | دالة |
| `جسونربكسيرفير_اسينك_ديسباتشير_ديسباتش_إلى_ريسبونس_بور` | `jsonrpcserver.async_dispatcher.dispatch_to_response_pure` | دالة |
| `جسونربكسيرفير_اسينك_ديسباتشير_ديسباتش_ديسيرياليزيد` | `jsonrpcserver.async_dispatcher.dispatch_deserialized` | دالة |
| `جسونربكسيرفير_اسينك_ديسباتشير_ديسباتش_ريكويست` | `jsonrpcserver.async_dispatcher.dispatch_request` | دالة |
| `جسونربكسيرفير_اسينك_ديسباتشير_ديسباتش_سينجل` | `jsonrpcserver.async_dispatcher.dispatch_single` | دالة |
| `جسونربكسيرفير_اسينك_ديسباتشير_ديسباتش_ميمبير` | `jsonrpcserver.async_dispatcher.dispatch_member` | دالة |
| `جسونربكسيرفير_اسينك_مين_ديسباتش_إلى_جسون` | `jsonrpcserver.async_main.dispatch_to_json` | دالة |
| `جسونربكسيرفير_اسينك_مين_ديسباتش_إلى_ريسبونس` | `jsonrpcserver.async_main.dispatch_to_response` | دالة |
| `جسونربكسيرفير_اسينك_مين_ديسباتش_إلى_سيرياليزابل` | `jsonrpcserver.async_main.dispatch_to_serializable` | دالة |
| `جسونربكسيرفير_ديسباتشير_إلى_ريسبونس` | `jsonrpcserver.dispatcher.to_response` | دالة |
| `جسونربكسيرفير_ديسباتشير_إلى_نتيجة` | `jsonrpcserver.dispatcher.to_result` | دالة |
| `جسونربكسيرفير_ديسباتشير_إنشاء_ريكويست` | `jsonrpcserver.dispatcher.create_request` | دالة |
| `جسونربكسيرفير_ديسباتشير_استثناء_بيانات` | `jsonrpcserver.dispatcher.exception_data` | دالة |
| `جسونربكسيرفير_ديسباتشير_استدعاء` | `jsonrpcserver.dispatcher.call` | دالة |
| `جسونربكسيرفير_ديسباتشير_باتش_تو_لارج_ريسبونس` | `jsonrpcserver.dispatcher.BatchTooLargeResponse` | دالة |
| `جسونربكسيرفير_ديسباتشير_تشيك_أقصى_باتش_حجم` | `jsonrpcserver.dispatcher.check_max_batch_size` | دالة |
| `جسونربكسيرفير_ديسباتشير_جلب_ميثود` | `jsonrpcserver.dispatcher.get_method` | دالة |
| `جسونربكسيرفير_ديسباتشير_ديسباتش_إلى_ريسبونس_بور` | `jsonrpcserver.dispatcher.dispatch_to_response_pure` | دالة |
| `جسونربكسيرفير_ديسباتشير_ديسباتش_ديسيرياليزيد` | `jsonrpcserver.dispatcher.dispatch_deserialized` | دالة |
| `جسونربكسيرفير_ديسباتشير_ديسباتش_ريكويست` | `jsonrpcserver.dispatcher.dispatch_request` | دالة |
| `جسونربكسيرفير_ديسباتشير_ديسباتش_سينجل` | `jsonrpcserver.dispatcher.dispatch_single` | دالة |
| `جسونربكسيرفير_ديسباتشير_ديسباتش_ميمبير` | `jsonrpcserver.dispatcher.dispatch_member` | دالة |
| `جسونربكسيرفير_ديسباتشير_ديسيرياليز_ريكويست` | `jsonrpcserver.dispatcher.deserialize_request` | دالة |
| `جسونربكسيرفير_ديسباتشير_سجل_ينفاليد_نتيجة` | `jsonrpcserver.dispatcher.log_invalid_result` | دالة |
| `جسونربكسيرفير_ديسباتشير_فاليدات_ارجس` | `jsonrpcserver.dispatcher.validate_args` | دالة |
| `جسونربكسيرفير_ديسباتشير_فاليدات_ريكويست` | `jsonrpcserver.dispatcher.validate_request` | دالة |
| `جسونربكسيرفير_ديسباتشير_فاليدات_نتيجة` | `jsonrpcserver.dispatcher.validate_result` | دالة |
| `جسونربكسيرفير_ديسباتشير_ميمبير_يد` | `jsonrpcserver.dispatcher.member_id` | دالة |
| `جسونربكسيرفير_ديسباتشير_نوت_نوتيفيكاتيون` | `jsonrpcserver.dispatcher.not_notification` | دالة |
| `جسونربكسيرفير_ديسباتشير_وارن_يف_وفير_6_0_باتش_حد` | `jsonrpcserver.dispatcher.warn_if_over_6_0_batch_limit` | دالة |
| `جسونربكسيرفير_ديسباتشير_يكستراكت_ارجس` | `jsonrpcserver.dispatcher.extract_args` | دالة |
| `جسونربكسيرفير_ديسباتشير_يكستراكت_قائمة` | `jsonrpcserver.dispatcher.extract_list` | دالة |
| `جسونربكسيرفير_ديسباتشير_يكستراكت_كوارجس` | `jsonrpcserver.dispatcher.extract_kwargs` | دالة |
| `جسونربكسيرفير_ديسباتشير_ينفاليد_نتيجة_خطأ` | `jsonrpcserver.dispatcher.InvalidResultError` | دالة |
| `جسونربكسيرفير_ريسبونس_إلى_خطأ_قاموس` | `jsonrpcserver.response.to_error_dict` | دالة |
| `جسونربكسيرفير_ريسبونس_إلى_سوكسيس_قاموس` | `jsonrpcserver.response.to_success_dict` | دالة |
| `جسونربكسيرفير_ريسبونس_إلى_سيرياليزابل` | `jsonrpcserver.response.to_serializable` | دالة |
| `جسونربكسيرفير_ريسبونس_إلى_سيرياليزابل_واحد` | `jsonrpcserver.response.to_serializable_one` | دالة |
| `جسونربكسيرفير_ريسبونس_إلى_قاموس` | `jsonrpcserver.response.to_dict` | دالة |
| `جسونربكسيرفير_ريسبونس_بارس_خطأ_ريسبونس` | `jsonrpcserver.response.ParseErrorResponse` | دالة |
| `جسونربكسيرفير_ريسبونس_خطأ_ريسبونس` | `jsonrpcserver.response.ErrorResponse` | دالة |
| `جسونربكسيرفير_ريسبونس_سوكسيس_ريسبونس` | `jsonrpcserver.response.SuccessResponse` | دالة |
| `جسونربكسيرفير_ريسبونس_سيرفير_خطأ_ريسبونس` | `jsonrpcserver.response.ServerErrorResponse` | دالة |
| `جسونربكسيرفير_ريسبونس_سيرياليز_خطأ` | `jsonrpcserver.response.serialize_error` | دالة |
| `جسونربكسيرفير_ريسبونس_سيرياليز_سوكسيس` | `jsonrpcserver.response.serialize_success` | دالة |
| `جسونربكسيرفير_ريسبونس_ميثود_نوت_فاوند_ريسبونس` | `jsonrpcserver.response.MethodNotFoundResponse` | دالة |
| `جسونربكسيرفير_ريسبونس_ينفاليد_ريكويست_ريسبونس` | `jsonrpcserver.response.InvalidRequestResponse` | دالة |
| `جسونربكسيرفير_ريكويست_ريكويست` | `jsonrpcserver.request.Request` | دالة |
| `جسونربكسيرفير_سيرفير_ريكويست_هاندلير` | `jsonrpcserver.server.RequestHandler` | دالة |
| `جسونربكسيرفير_سيرفير_ريكويست_هاندلير_دو_POST` | `jsonrpcserver.server.RequestHandler.do_POST` | دالة |
| `جسونربكسيرفير_سيرفير_ريكويست_هاندلير_سجل_ميساج` | `jsonrpcserver.server.RequestHandler.log_message` | دالة |
| `جسونربكسيرفير_سيرفير_سيرف` | `jsonrpcserver.server.serve` | دالة |
| `جسونربكسيرفير_سيرفير_ليستينينج_ميساج` | `jsonrpcserver.server.listening_message` | دالة |
| `جسونربكسيرفير_سينتينيلس_سينتينيل` | `jsonrpcserver.sentinels.Sentinel` | دالة |
| `جسونربكسيرفير_ميثودس_ميثود` | `jsonrpcserver.methods.method` | دالة |
| `جسونربكسيرفير_مين_افتراضي_ديسيرياليزير` | `jsonrpcserver.main.default_deserializer` | دالة |
| `جسونربكسيرفير_مين_افتراضي_سيرياليزير` | `jsonrpcserver.main.default_serializer` | دالة |
| `جسونربكسيرفير_مين_ديسباتش_إلى_جسون` | `jsonrpcserver.main.dispatch_to_json` | دالة |
| `جسونربكسيرفير_مين_ديسباتش_إلى_ريسبونس` | `jsonrpcserver.main.dispatch_to_response` | دالة |
| `جسونربكسيرفير_مين_ديسباتش_إلى_سيرياليزابل` | `jsonrpcserver.main.dispatch_to_serializable` | دالة |
| `جسونربكسيرفير_مين_سيرياليز` | `jsonrpcserver.main.serialize` | دالة |
| `جسونربكسيرفير_مين_سيرياليز_واحد` | `jsonrpcserver.main.serialize_one` | دالة |
| `جسونربكسيرفير_نتيجة_خطأ` | `jsonrpcserver.result.Error` | دالة |
| `جسونربكسيرفير_نتيجة_خطأ_نتيجة` | `jsonrpcserver.result.ErrorResult` | دالة |
| `جسونربكسيرفير_نتيجة_سوكسيس` | `jsonrpcserver.result.Success` | دالة |
| `جسونربكسيرفير_نتيجة_سوكسيس_نتيجة` | `jsonrpcserver.result.SuccessResult` | دالة |
| `جسونربكسيرفير_نتيجة_ميثود_نوت_فاوند_نتيجة` | `jsonrpcserver.result.MethodNotFoundResult` | دالة |
| `جسونربكسيرفير_نتيجة_ينتيرنال_خطأ_نتيجة` | `jsonrpcserver.result.InternalErrorResult` | دالة |
| `جسونربكسيرفير_نتيجة_ينفاليد_بارامس` | `jsonrpcserver.result.InvalidParams` | دالة |
| `جسونربكسيرفير_نتيجة_ينفاليد_بارامس_نتيجة` | `jsonrpcserver.result.InvalidParamsResult` | دالة |
| `جسونربكسيرفير_وتيلس_كومبوس` | `jsonrpcserver.utils.compose` | دالة |
| `جسونربكسيرفير_وتيلس_ماك_قائمة` | `jsonrpcserver.utils.make_list` | دالة |
| `جسونربكسيرفير_وتيلس_وارن_يف_ينفاليد_خطأ` | `jsonrpcserver.utils.warn_if_invalid_error` | دالة |
| `جسونربكسيرفير_وتيلس_ونوراب` | `jsonrpcserver.utils.unwrap` | دالة |
| `جسونربكسيرفير_وتيلس_يدينتيتي` | `jsonrpcserver.utils.identity` | دالة |
| `جسونربكسيرفير_يكسيبتيونس_جسون_ربك_خطأ` | `jsonrpcserver.exceptions.JsonRpcError` | دالة |
| `جسونربكسيرفير_ريسبونس_ERROR_PARSE_ERROR` | `jsonrpcserver.response.ERROR_PARSE_ERROR` | ثابت |
| `جسونربكسيرفير_ريسبونس_ERROR_سيرفير_ERROR` | `jsonrpcserver.response.ERROR_SERVER_ERROR` | ثابت |
| `جسونربكسيرفير_ريسبونس_ERROR_ميثود_NOT_FOUND` | `jsonrpcserver.response.ERROR_METHOD_NOT_FOUND` | ثابت |
| `جسونربكسيرفير_ريسبونس_ERROR_ينفاليد_ريكويست` | `jsonrpcserver.response.ERROR_INVALID_REQUEST` | ثابت |
| `جسونربكسيرفير_كوديس_ERROR_PARSE_ERROR` | `jsonrpcserver.codes.ERROR_PARSE_ERROR` | ثابت |
| `جسونربكسيرفير_كوديس_ERROR_سيرفير_ERROR` | `jsonrpcserver.codes.ERROR_SERVER_ERROR` | ثابت |
| `جسونربكسيرفير_كوديس_ERROR_ميثود_NOT_FOUND` | `jsonrpcserver.codes.ERROR_METHOD_NOT_FOUND` | ثابت |
| `جسونربكسيرفير_كوديس_ERROR_ينتيرنال_ERROR` | `jsonrpcserver.codes.ERROR_INTERNAL_ERROR` | ثابت |
| `جسونربكسيرفير_كوديس_ERROR_ينفاليد_بارامس` | `jsonrpcserver.codes.ERROR_INVALID_PARAMS` | ثابت |
| `جسونربكسيرفير_كوديس_ERROR_ينفاليد_ريكويست` | `jsonrpcserver.codes.ERROR_INVALID_REQUEST` | ثابت |
| `جسونربكسيرفير_مين_ERROR_ينتيرنال_ERROR` | `jsonrpcserver.main.ERROR_INTERNAL_ERROR` | ثابت |
| `جسونربكسيرفير_نتيجة_ERROR_ميثود_NOT_FOUND` | `jsonrpcserver.result.ERROR_METHOD_NOT_FOUND` | ثابت |
| `جسونربكسيرفير_نتيجة_ERROR_ينتيرنال_ERROR` | `jsonrpcserver.result.ERROR_INTERNAL_ERROR` | ثابت |
| `جسونربكسيرفير_نتيجة_ERROR_ينفاليد_بارامس` | `jsonrpcserver.result.ERROR_INVALID_PARAMS` | ثابت |

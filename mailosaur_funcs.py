"""مولّد تلقائياً — مكتبة mailosaur لـ APL.

مكتبة mailosaur للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mailosaur، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MAILOSAUR_FUNCS = {
    "ميلوساور_موديلس_اتاتشمينت_اتاتشمينت": "mailosaur.models.attachment.Attachment",
    "ميلوساور_موديلس_اتاتشمينت_اتاتشمينت_إلى_جسون": "mailosaur.models.attachment.Attachment.to_json",
    "ميلوساور_موديلس_بريفيو_بريفيو": "mailosaur.models.preview.Preview",
    "ميلوساور_موديلس_بريفيو_بريفيو_إلى_جسون": "mailosaur.models.preview.Preview.to_json",
    "ميلوساور_موديلس_بريفيو_ريكويست_خيارات_بريفيو_ريكويست_خيارات": "mailosaur.models.preview_request_options.PreviewRequestOptions",
    "ميلوساور_موديلس_بريفيو_ريكويست_خيارات_بريفيو_ريكويست_خيارات_إلى_جسون": "mailosaur.models.preview_request_options.PreviewRequestOptions.to_json",
    "ميلوساور_موديلس_بريفيو_قائمة_نتيجة_بريفيو_قائمة_نتيجة": "mailosaur.models.preview_list_result.PreviewListResult",
    "ميلوساور_موديلس_بلوك_قائمة_نتيجة_بلوك_قائمة_نتيجة": "mailosaur.models.block_list_result.BlockListResult",
    "ميلوساور_موديلس_دنس_ريكوردس_دنس_ريكوردس": "mailosaur.models.dns_records.DnsRecords",
    "ميلوساور_موديلس_ديفيك_إنشاء_خيارات_ديفيك_إنشاء_خيارات": "mailosaur.models.device_create_options.DeviceCreateOptions",
    "ميلوساور_موديلس_ديفيك_إنشاء_خيارات_ديفيك_إنشاء_خيارات_إلى_جسون": "mailosaur.models.device_create_options.DeviceCreateOptions.to_json",
    "ميلوساور_موديلس_ديفيك_ديفيك": "mailosaur.models.device.Device",
    "ميلوساور_موديلس_ديفيك_قائمة_نتيجة_ديفيك_قائمة_نتيجة": "mailosaur.models.device_list_result.DeviceListResult",
    "ميلوساور_موديلس_ديليفيرابيليتي_ريبورت_ديليفيرابيليتي_ريبورت": "mailosaur.models.deliverability_report.DeliverabilityReport",
    "ميلوساور_موديلس_سبام_اساسين_رول_سبام_اساسين_رول": "mailosaur.models.spam_assassin_rule.SpamAssassinRule",
    "ميلوساور_موديلس_سبام_اساسين_نتيجة_سبام_اساسين_نتيجة": "mailosaur.models.spam_assassin_result.SpamAssassinResult",
    "ميلوساور_موديلس_سبام_اناليسيس_نتيجة_سبام_اناليسيس_نتيجة": "mailosaur.models.spam_analysis_result.SpamAnalysisResult",
    "ميلوساور_موديلس_سبام_صفّي_ريسولتس_سبام_صفّي_ريسولتس": "mailosaur.models.spam_filter_results.SpamFilterResults",
    "ميلوساور_موديلس_سيرتش_كريتيريا_سيرتش_كريتيريا": "mailosaur.models.search_criteria.SearchCriteria",
    "ميلوساور_موديلس_سيرتش_كريتيريا_سيرتش_كريتيريا_إلى_جسون": "mailosaur.models.search_criteria.SearchCriteria.to_json",
    "ميلوساور_موديلس_سيرفير_إنشاء_خيارات_سيرفير_إنشاء_خيارات": "mailosaur.models.server_create_options.ServerCreateOptions",
    "ميلوساور_موديلس_سيرفير_إنشاء_خيارات_سيرفير_إنشاء_خيارات_إلى_جسون": "mailosaur.models.server_create_options.ServerCreateOptions.to_json",
    "ميلوساور_موديلس_سيرفير_سيرفير": "mailosaur.models.server.Server",
    "ميلوساور_موديلس_سيرفير_سيرفير_إلى_جسون": "mailosaur.models.server.Server.to_json",
    "ميلوساور_موديلس_سيرفير_قائمة_نتيجة_سيرفير_قائمة_نتيجة": "mailosaur.models.server_list_result.ServerListResult",
    "ميلوساور_موديلس_كود_كود": "mailosaur.models.code.Code",
    "ميلوساور_موديلس_كونتينت_كونتينت": "mailosaur.models.content.Content",
    "ميلوساور_موديلس_لينك_لينك": "mailosaur.models.link.Link",
    "ميلوساور_موديلس_ميتاداتا_ميتاداتا": "mailosaur.models.metadata.Metadata",
    "ميلوساور_موديلس_ميساج_إنشاء_خيارات_ميساج_إنشاء_خيارات": "mailosaur.models.message_create_options.MessageCreateOptions",
    "ميلوساور_موديلس_ميساج_إنشاء_خيارات_ميساج_إنشاء_خيارات_إلى_جسون": "mailosaur.models.message_create_options.MessageCreateOptions.to_json",
    "ميلوساور_موديلس_ميساج_ادريس_ميساج_ادريس": "mailosaur.models.message_address.MessageAddress",
    "ميلوساور_موديلس_ميساج_ريبلي_خيارات_ميساج_ريبلي_خيارات": "mailosaur.models.message_reply_options.MessageReplyOptions",
    "ميلوساور_موديلس_ميساج_ريبلي_خيارات_ميساج_ريبلي_خيارات_إلى_جسون": "mailosaur.models.message_reply_options.MessageReplyOptions.to_json",
    "ميلوساور_موديلس_ميساج_سوماري_ميساج_سوماري": "mailosaur.models.message_summary.MessageSummary",
    "ميلوساور_موديلس_ميساج_فوروارد_خيارات_ميساج_فوروارد_خيارات": "mailosaur.models.message_forward_options.MessageForwardOptions",
    "ميلوساور_موديلس_ميساج_فوروارد_خيارات_ميساج_فوروارد_خيارات_إلى_جسون": "mailosaur.models.message_forward_options.MessageForwardOptions.to_json",
    "ميلوساور_موديلس_ميساج_قائمة_نتيجة_ميساج_قائمة_نتيجة": "mailosaur.models.message_list_result.MessageListResult",
    "ميلوساور_موديلس_ميساج_كونتينت_ميساج_كونتينت": "mailosaur.models.message_content.MessageContent",
    "ميلوساور_موديلس_ميساج_ميساج": "mailosaur.models.message.Message",
    "ميلوساور_موديلس_ميساج_هيدير_ميساج_هيدير": "mailosaur.models.message_header.MessageHeader",
    "ميلوساور_موديلس_ميلوساور_استثناء_ميلوساور_استثناء": "mailosaur.models.mailosaur_exception.MailosaurException",
    "ميلوساور_موديلس_نتيجة_ينوم_نتيجة_ينوم": "mailosaur.models.result_enum.ResultEnum",
    "ميلوساور_موديلس_وتب_نتيجة_وتب_نتيجة": "mailosaur.models.otp_result.OtpResult",
    "ميلوساور_موديلس_وساج_اكاونت_حد_وساج_اكاونت_حد": "mailosaur.models.usage_account_limit.UsageAccountLimit",
    "ميلوساور_موديلس_وساج_اكاونت_ليميتس_وساج_اكاونت_ليميتس": "mailosaur.models.usage_account_limits.UsageAccountLimits",
    "ميلوساور_موديلس_وساج_ترانساكتيون_قائمة_نتيجة_وساج_ترانساكتيون_قائمة_نتيجة": "mailosaur.models.usage_transaction_list_result.UsageTransactionListResult",
    "ميلوساور_موديلس_وساج_ترانساكتيون_وساج_ترانساكتيون": "mailosaur.models.usage_transaction.UsageTransaction",
    "ميلوساور_موديلس_يماج_يماج": "mailosaur.models.image.Image",
    "ميلوساور_موديلس_يميل_اوثينتيكاتيون_نتيجة_يميل_اوثينتيكاتيون_نتيجة": "mailosaur.models.email_authentication_result.EmailAuthenticationResult",
    "ميلوساور_موديلس_يميل_كلينت_قائمة_نتيجة_يميل_كلينت_قائمة_نتيجة": "mailosaur.models.email_client_list_result.EmailClientListResult",
    "ميلوساور_موديلس_يميل_كلينت_يميل_كلينت": "mailosaur.models.email_client.EmailClient",
    "ميلوساور_موديلس_يميل_كلينت_يميل_كلينت_إلى_جسون": "mailosaur.models.email_client.EmailClient.to_json",
    "ميلوساور_ميلوساور_كلينت_ميلوساور_كلينت": "mailosaur.mailosaur_client.MailosaurClient",
    "ميلوساور_ميلوساور_كلينت_ميلوساور_كلينت_هاندل_هتب_خطأ": "mailosaur.mailosaur_client.MailosaurClient.handle_http_error",
    "ميلوساور_وبيراتيونس_اناليسيس_وبيراتيونس_اناليسيس_وبيراتيونس": "mailosaur.operations.analysis_operations.AnalysisOperations",
    "ميلوساور_وبيراتيونس_اناليسيس_وبيراتيونس_اناليسيس_وبيراتيونس_ديليفيرابيليتي": "mailosaur.operations.analysis_operations.AnalysisOperations.deliverability",
    "ميلوساور_وبيراتيونس_اناليسيس_وبيراتيونس_اناليسيس_وبيراتيونس_سبام": "mailosaur.operations.analysis_operations.AnalysisOperations.spam",
    "ميلوساور_وبيراتيونس_بريفيوس_وبيراتيونس_بريفيوس_وبيراتيونس": "mailosaur.operations.previews_operations.PreviewsOperations",
    "ميلوساور_وبيراتيونس_بريفيوس_وبيراتيونس_بريفيوس_وبيراتيونس_قائمة_يميل_كلينتس": "mailosaur.operations.previews_operations.PreviewsOperations.list_email_clients",
    "ميلوساور_وبيراتيونس_ديفيسيس_وبيراتيونس_ديفيسيس_وبيراتيونس": "mailosaur.operations.devices_operations.DevicesOperations",
    "ميلوساور_وبيراتيونس_ديفيسيس_وبيراتيونس_ديفيسيس_وبيراتيونس_إنشاء": "mailosaur.operations.devices_operations.DevicesOperations.create",
    "ميلوساور_وبيراتيونس_ديفيسيس_وبيراتيونس_ديفيسيس_وبيراتيونس_احذف": "mailosaur.operations.devices_operations.DevicesOperations.delete",
    "ميلوساور_وبيراتيونس_ديفيسيس_وبيراتيونس_ديفيسيس_وبيراتيونس_جينيرات_يميل_ادريس": "mailosaur.operations.devices_operations.DevicesOperations.generate_email_address",
    "ميلوساور_وبيراتيونس_ديفيسيس_وبيراتيونس_ديفيسيس_وبيراتيونس_قائمة": "mailosaur.operations.devices_operations.DevicesOperations.list",
    "ميلوساور_وبيراتيونس_ديفيسيس_وبيراتيونس_ديفيسيس_وبيراتيونس_وتب": "mailosaur.operations.devices_operations.DevicesOperations.otp",
    "ميلوساور_وبيراتيونس_سيرفيرس_وبيراتيونس_سيرفيرس_وبيراتيونس": "mailosaur.operations.servers_operations.ServersOperations",
    "ميلوساور_وبيراتيونس_سيرفيرس_وبيراتيونس_سيرفيرس_وبيراتيونس_إنشاء": "mailosaur.operations.servers_operations.ServersOperations.create",
    "ميلوساور_وبيراتيونس_سيرفيرس_وبيراتيونس_سيرفيرس_وبيراتيونس_احذف": "mailosaur.operations.servers_operations.ServersOperations.delete",
    "ميلوساور_وبيراتيونس_سيرفيرس_وبيراتيونس_سيرفيرس_وبيراتيونس_جلب": "mailosaur.operations.servers_operations.ServersOperations.get",
    "ميلوساور_وبيراتيونس_سيرفيرس_وبيراتيونس_سيرفيرس_وبيراتيونس_جلب_باسورد": "mailosaur.operations.servers_operations.ServersOperations.get_password",
    "ميلوساور_وبيراتيونس_سيرفيرس_وبيراتيونس_سيرفيرس_وبيراتيونس_جينيرات_يميل_ادريس": "mailosaur.operations.servers_operations.ServersOperations.generate_email_address",
    "ميلوساور_وبيراتيونس_سيرفيرس_وبيراتيونس_سيرفيرس_وبيراتيونس_حدّث": "mailosaur.operations.servers_operations.ServersOperations.update",
    "ميلوساور_وبيراتيونس_سيرفيرس_وبيراتيونس_سيرفيرس_وبيراتيونس_قائمة": "mailosaur.operations.servers_operations.ServersOperations.list",
    "ميلوساور_وبيراتيونس_فيليس_وبيراتيونس_فيليس_وبيراتيونس": "mailosaur.operations.files_operations.FilesOperations",
    "ميلوساور_وبيراتيونس_فيليس_وبيراتيونس_فيليس_وبيراتيونس_جلب_اتاتشمينت": "mailosaur.operations.files_operations.FilesOperations.get_attachment",
    "ميلوساور_وبيراتيونس_فيليس_وبيراتيونس_فيليس_وبيراتيونس_جلب_بريفيو": "mailosaur.operations.files_operations.FilesOperations.get_preview",
    "ميلوساور_وبيراتيونس_فيليس_وبيراتيونس_فيليس_وبيراتيونس_جلب_يميل": "mailosaur.operations.files_operations.FilesOperations.get_email",
    "ميلوساور_وبيراتيونس_ميساجيس_وبيراتيونس_ميساجيس_وبيراتيونس": "mailosaur.operations.messages_operations.MessagesOperations",
    "ميلوساور_وبيراتيونس_ميساجيس_وبيراتيونس_ميساجيس_وبيراتيونس_إنشاء": "mailosaur.operations.messages_operations.MessagesOperations.create",
    "ميلوساور_وبيراتيونس_ميساجيس_وبيراتيونس_ميساجيس_وبيراتيونس_احذف": "mailosaur.operations.messages_operations.MessagesOperations.delete",
    "ميلوساور_وبيراتيونس_ميساجيس_وبيراتيونس_ميساجيس_وبيراتيونس_احذف_كل": "mailosaur.operations.messages_operations.MessagesOperations.delete_all",
    "ميلوساور_وبيراتيونس_ميساجيس_وبيراتيونس_ميساجيس_وبيراتيونس_جلب": "mailosaur.operations.messages_operations.MessagesOperations.get",
    "ميلوساور_وبيراتيونس_ميساجيس_وبيراتيونس_ميساجيس_وبيراتيونس_جلب_حسب_يد": "mailosaur.operations.messages_operations.MessagesOperations.get_by_id",
    "ميلوساور_وبيراتيونس_ميساجيس_وبيراتيونس_ميساجيس_وبيراتيونس_جينيرات_بريفيوس": "mailosaur.operations.messages_operations.MessagesOperations.generate_previews",
    "ميلوساور_وبيراتيونس_ميساجيس_وبيراتيونس_ميساجيس_وبيراتيونس_ريبلي": "mailosaur.operations.messages_operations.MessagesOperations.reply",
    "ميلوساور_وبيراتيونس_ميساجيس_وبيراتيونس_ميساجيس_وبيراتيونس_سيرتش": "mailosaur.operations.messages_operations.MessagesOperations.search",
    "ميلوساور_وبيراتيونس_ميساجيس_وبيراتيونس_ميساجيس_وبيراتيونس_فوروارد": "mailosaur.operations.messages_operations.MessagesOperations.forward",
    "ميلوساور_وبيراتيونس_ميساجيس_وبيراتيونس_ميساجيس_وبيراتيونس_قائمة": "mailosaur.operations.messages_operations.MessagesOperations.list",
    "ميلوساور_وبيراتيونس_وساج_وبيراتيونس_وساج_وبيراتيونس": "mailosaur.operations.usage_operations.UsageOperations",
    "ميلوساور_وبيراتيونس_وساج_وبيراتيونس_وساج_وبيراتيونس_ترانساكتيونس": "mailosaur.operations.usage_operations.UsageOperations.transactions",
    "ميلوساور_وبيراتيونس_وساج_وبيراتيونس_وساج_وبيراتيونس_ليميتس": "mailosaur.operations.usage_operations.UsageOperations.limits",
}

MAILOSAUR_CONSTS = {
    "ميلوساور_فيرسيون_فيرسيون": "mailosaur.version.VERSION",
}

IMPORT_MODULES = ['mailosaur', 'mailosaur.mailosaur_client', 'mailosaur.models.attachment', 'mailosaur.models.block_list_result', 'mailosaur.models.code', 'mailosaur.models.content', 'mailosaur.models.deliverability_report', 'mailosaur.models.device', 'mailosaur.models.device_create_options', 'mailosaur.models.device_list_result', 'mailosaur.models.dns_records', 'mailosaur.models.email_authentication_result', 'mailosaur.models.email_client', 'mailosaur.models.email_client_list_result', 'mailosaur.models.image', 'mailosaur.models.link', 'mailosaur.models.mailosaur_exception', 'mailosaur.models.message', 'mailosaur.models.message_address', 'mailosaur.models.message_content', 'mailosaur.models.message_create_options', 'mailosaur.models.message_forward_options', 'mailosaur.models.message_header', 'mailosaur.models.message_list_result', 'mailosaur.models.message_reply_options', 'mailosaur.models.message_summary', 'mailosaur.models.metadata', 'mailosaur.models.otp_result', 'mailosaur.models.preview', 'mailosaur.models.preview_list_result', 'mailosaur.models.preview_request_options', 'mailosaur.models.result_enum', 'mailosaur.models.search_criteria', 'mailosaur.models.server', 'mailosaur.models.server_create_options', 'mailosaur.models.server_list_result', 'mailosaur.models.spam_analysis_result', 'mailosaur.models.spam_assassin_result', 'mailosaur.models.spam_assassin_rule', 'mailosaur.models.spam_filter_results', 'mailosaur.models.usage_account_limit', 'mailosaur.models.usage_account_limits', 'mailosaur.models.usage_transaction', 'mailosaur.models.usage_transaction_list_result', 'mailosaur.operations.analysis_operations', 'mailosaur.operations.devices_operations', 'mailosaur.operations.files_operations', 'mailosaur.operations.messages_operations', 'mailosaur.operations.previews_operations', 'mailosaur.operations.servers_operations', 'mailosaur.operations.usage_operations', 'mailosaur.version']
IMPORT_CHECK = r"(?<![\w.])(?:mailosaur)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MAILOSAUR_HELP = [
    "# mailosaur - مكتبة mailosaur للغة APL",
]

_MAILOSAUR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mailosaur_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MAILOSAUR_CONSTS:
        return MAILOSAUR_CONSTS[word]
    if word in MAILOSAUR_FUNCS:
        return MAILOSAUR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MAILOSAUR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MAILOSAUR_TOKEN.sub(_mailosaur_replace, text)

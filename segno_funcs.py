"""مولّد تلقائياً — مكتبة segno لـ APL.

رموز QR.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية segno، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SEGNO_FUNCS = {
    "سيجنو_QR_كود": "segno.QRCode",
    "سيجنو_QR_كود_بنج_بيانات_وري": "segno.QRCode.png_data_uri",
    "سيجنو_QR_كود_تسلسل": "segno.QRCodeSequence",
    "سيجنو_QR_كود_تسلسل_تيرمينال": "segno.QRCodeSequence.terminal",
    "سيجنو_QR_كود_تسلسل_ساف": "segno.QRCodeSequence.save",
    "سيجنو_QR_كود_تيرمينال": "segno.QRCode.terminal",
    "سيجنو_QR_كود_ساف": "segno.QRCode.save",
    "سيجنو_QR_كود_سفج_بيانات_وري": "segno.QRCode.svg_data_uri",
    "سيجنو_QR_كود_سفج_ينلين": "segno.QRCode.svg_inline",
    "سيجنو_QR_كود_سيمبول_حجم": "segno.QRCode.symbol_size",
    "سيجنو_QR_كود_شو": "segno.QRCode.show",
    "سيجنو_QR_كود_ماتريكس_تكرار": "segno.QRCode.matrix_iter",
    "سيجنو_كلي_بارس": "segno.cli.parse",
    "سيجنو_كلي_بويلد_إعداد": "segno.cli.build_config",
    "سيجنو_كلي_ماك_بارسير": "segno.cli.make_parser",
    "سيجنو_كلي_ماك_كود": "segno.cli.make_code",
    "سيجنو_كلي_مين": "segno.cli.main",
    "سيجنو_كونستس_EC": "segno.consts.EC",
    "سيجنو_ماك": "segno.make",
    "سيجنو_ماك_تسلسل": "segno.make_sequence",
    "سيجنو_ماك_قر": "segno.make_qr",
    "سيجنو_ماك_ميكرو": "segno.make_micro",
    "سيجنو_هيلبيرس_ماك_جيو": "segno.helpers.make_geo",
    "سيجنو_هيلبيرس_ماك_جيو_بيانات": "segno.helpers.make_geo_data",
    "سيجنو_هيلبيرس_ماك_فكارد": "segno.helpers.make_vcard",
    "سيجنو_هيلبيرس_ماك_فكارد_بيانات": "segno.helpers.make_vcard_data",
    "سيجنو_هيلبيرس_ماك_ماك_يميل_بيانات": "segno.helpers.make_make_email_data",
    "سيجنو_هيلبيرس_ماك_ميكارد": "segno.helpers.make_mecard",
    "سيجنو_هيلبيرس_ماك_ميكارد_بيانات": "segno.helpers.make_mecard_data",
    "سيجنو_هيلبيرس_ماك_ويفي": "segno.helpers.make_wifi",
    "سيجنو_هيلبيرس_ماك_ويفي_بيانات": "segno.helpers.make_wifi_data",
    "سيجنو_هيلبيرس_ماك_يبك_قر": "segno.helpers.make_epc_qr",
    "سيجنو_هيلبيرس_ماك_يميل": "segno.helpers.make_email",
    "سيجنو_وتيلس_تشيك_فاليد_بوردير": "segno.utils.check_valid_border",
    "سيجنو_وتيلس_تشيك_فاليد_سكال": "segno.utils.check_valid_scale",
    "سيجنو_وتيلس_جلب_افتراضي_بوردير_حجم": "segno.utils.get_default_border_size",
    "سيجنو_وتيلس_جلب_بوردير": "segno.utils.get_border",
    "سيجنو_وتيلس_جلب_سيمبول_حجم": "segno.utils.get_symbol_size",
    "سيجنو_وتيلس_ماتريكس_إلى_أسطر": "segno.utils.matrix_to_lines",
    "سيجنو_وتيلس_ماتريكس_تكرار": "segno.utils.matrix_iter",
    "سيجنو_وتيلس_ماتريكس_تكرار_فيربوس": "segno.utils.matrix_iter_verbose",
    "سيجنو_وريتيرس_اس_بنج_بيانات_وري": "segno.writers.as_png_data_uri",
    "سيجنو_وريتيرس_اس_سفج_بيانات_وري": "segno.writers.as_svg_data_uri",
    "سيجنو_وريتيرس_اكتب_بام": "segno.writers.write_pam",
    "سيجنو_وريتيرس_اكتب_بدف": "segno.writers.write_pdf",
    "سيجنو_وريتيرس_اكتب_بم": "segno.writers.write_pbm",
    "سيجنو_وريتيرس_اكتب_بم_2": "segno.writers.write_ppm",
    "سيجنو_وريتيرس_اكتب_بنج": "segno.writers.write_png",
    "سيجنو_وريتيرس_اكتب_تكست": "segno.writers.write_txt",
    "سيجنو_وريتيرس_اكتب_تيرمينال": "segno.writers.write_terminal",
    "سيجنو_وريتيرس_اكتب_تيرمينال_كومباكت": "segno.writers.write_terminal_compact",
    "سيجنو_وريتيرس_اكتب_تيرمينال_وين": "segno.writers.write_terminal_win",
    "سيجنو_وريتيرس_اكتب_تيكس": "segno.writers.write_tex",
    "سيجنو_وريتيرس_اكتب_سفج": "segno.writers.write_svg",
    "سيجنو_وريتيرس_اكتب_سفج_ديبوج": "segno.writers.write_svg_debug",
    "سيجنو_وريتيرس_اكتب_كسبم": "segno.writers.write_xbm",
    "سيجنو_وريتيرس_اكتب_كسبم_2": "segno.writers.write_xpm",
    "سيجنو_وريتيرس_اكتب_يبس": "segno.writers.write_eps",
    "سيجنو_وريتيرس_ساف": "segno.writers.save",
    "سيجنو_وريتيرس_كولور_إلى_رجب_هيكس": "segno.writers.color_to_rgb_hex",
    "سيجنو_وريتيرس_كولورفول": "segno.writers.colorful",
    "سيجنو_وريتيرس_وريتابل": "segno.writers.writable",
    "سيجنو_ينكودير_أضف_اليجنمينت_باتيرنس": "segno.encoder.add_alignment_patterns",
    "سيجنو_ينكودير_أضف_تيمينج_باتيرن": "segno.encoder.add_timing_pattern",
    "سيجنو_ينكودير_أضف_فورمات_معلومات": "segno.encoder.add_format_info",
    "سيجنو_ينكودير_أضف_فيرسيون_معلومات": "segno.encoder.add_version_info",
    "سيجنو_ينكودير_أضف_فيندير_باتيرنس": "segno.encoder.add_finder_patterns",
    "سيجنو_ينكودير_أضف_كوديوردس": "segno.encoder.add_codewords",
    "سيجنو_ينكودير_ابلي_ماسك": "segno.encoder.apply_mask",
    "سيجنو_ينكودير_اكتب_بادينج_بيتس": "segno.encoder.write_padding_bits",
    "سيجنو_ينكودير_اكتب_تيرميناتور": "segno.encoder.write_terminator",
    "سيجنو_ينكودير_اكتب_حشو_كوديوردس": "segno.encoder.write_pad_codewords",
    "سيجنو_ينكودير_اكتب_سيجمينت": "segno.encoder.write_segment",
    "سيجنو_ينكودير_بريبار_بيانات": "segno.encoder.prepare_data",
    "سيجنو_ينكودير_بوست_خطأ_ليفيل": "segno.encoder.boost_error_level",
    "سيجنو_ينكودير_بوفير": "segno.encoder.Buffer",
    "سيجنو_ينكودير_بوفير_ألحق_بيتس": "segno.encoder.Buffer.append_bits",
    "سيجنو_ينكودير_بوفير_توينتس": "segno.encoder.Buffer.toints",
    "سيجنو_ينكودير_بوفير_جيتبيتس": "segno.encoder.Buffer.getbits",
    "سيجنو_ينكودير_بوفير_مدّد": "segno.encoder.Buffer.extend",
    "سيجنو_ينكودير_بيانات_إلى_بايتات": "segno.encoder.data_to_bytes",
    "سيجنو_ينكودير_بيانات_وفيرفلو_خطأ": "segno.encoder.DataOverflowError",
    "سيجنو_ينكودير_جد_اند_ابلي_بيست_ماسك": "segno.encoder.find_and_apply_best_mask",
    "سيجنو_ينكودير_جد_فيرسيون": "segno.encoder.find_version",
    "سيجنو_ينكودير_جد_مينيموم_فيرسيون_فور_نمط": "segno.encoder.find_minimum_version_for_mode",
    "سيجنو_ينكودير_جد_نمط": "segno.encoder.find_mode",
    "سيجنو_ينكودير_جلب_بيانات_ماسك_فونكتيونس": "segno.encoder.get_data_mask_functions",
    "سيجنو_ينكودير_جلب_خطأ_اسم": "segno.encoder.get_error_name",
    "سيجنو_ينكودير_جلب_فيرسيون_اسم": "segno.encoder.get_version_name",
    "سيجنو_ينكودير_جلب_نمط_اسم": "segno.encoder.get_mode_name",
    "سيجنو_ينكودير_جلب_يسي_اسيجنمينت_رقم": "segno.encoder.get_eci_assignment_number",
    "سيجنو_ينكودير_سيجمينتس": "segno.encoder.Segments",
    "سيجنو_ينكودير_سيجمينتس_أضف_سيجمينت": "segno.encoder.Segments.add_segment",
    "سيجنو_ينكودير_سيجمينتس_بيت_طول_ويث_وفيرهيد": "segno.encoder.Segments.bit_length_with_overhead",
    "سيجنو_ينكودير_فيرسيون_مدى": "segno.encoder.version_range",
    "سيجنو_ينكودير_كالك_ستروكتوريد_ألحق_باريتي": "segno.encoder.calc_structured_append_parity",
    "سيجنو_ينكودير_كالك_فورمات_معلومات": "segno.encoder.calc_format_info",
    "سيجنو_ينكودير_كالك_ماتريكس_حجم": "segno.encoder.calc_matrix_size",
    "سيجنو_ينكودير_كود": "segno.encoder.Code",
    "سيجنو_ينكودير_ماسك_سكوريس": "segno.encoder.mask_scores",
    "سيجنو_ينكودير_ماك_بلوكس": "segno.encoder.make_blocks",
    "سيجنو_ينكودير_ماك_سيجمينت": "segno.encoder.make_segment",
    "سيجنو_ينكودير_ماك_فينال_ميساج": "segno.encoder.make_final_message",
    "سيجنو_ينكودير_ماك_ماتريكس": "segno.encoder.make_matrix",
    "سيجنو_ينكودير_نورماليز_فيرسيون": "segno.encoder.normalize_version",
    "سيجنو_ينكودير_نورماليز_ماسك": "segno.encoder.normalize_mask",
    "سيجنو_ينكودير_نورماليز_نمط": "segno.encoder.normalize_mode",
    "سيجنو_ينكودير_نورماليز_يرورليفيل": "segno.encoder.normalize_errorlevel",
    "سيجنو_ينكودير_يس_الفانوميريك": "segno.encoder.is_alphanumeric",
    "سيجنو_ينكودير_يس_كانجي": "segno.encoder.is_kanji",
    "سيجنو_ينكودير_يس_نمط_سوبورتيد": "segno.encoder.is_mode_supported",
    "سيجنو_ينكودير_يفالوات_ماسك": "segno.encoder.evaluate_mask",
    "سيجنو_ينكودير_يفالوات_ميكرو_ماسك": "segno.encoder.evaluate_micro_mask",
    "سيجنو_ينكودير_ينكود": "segno.encoder.encode",
    "سيجنو_ينكودير_ينكود_تسلسل": "segno.encoder.encode_sequence",
}

SEGNO_CONSTS = {
    "سيجنو_كونستس_ERROR_LEVEL_H": "segno.consts.ERROR_LEVEL_H",
    "سيجنو_كونستس_ERROR_LEVEL_L": "segno.consts.ERROR_LEVEL_L",
    "سيجنو_كونستس_ERROR_LEVEL_M": "segno.consts.ERROR_LEVEL_M",
    "سيجنو_كونستس_ERROR_LEVEL_Q": "segno.consts.ERROR_LEVEL_Q",
    "سيجنو_كونستس_HANZI_ينكودينج": "segno.consts.HANZI_ENCODING",
    "سيجنو_كونستس_KANJI_ينكودينج": "segno.consts.KANJI_ENCODING",
    "سيجنو_كونستس_MODE_BYTE": "segno.consts.MODE_BYTE",
    "سيجنو_كونستس_MODE_ECI": "segno.consts.MODE_ECI",
    "سيجنو_كونستس_MODE_HANZI": "segno.consts.MODE_HANZI",
    "سيجنو_كونستس_MODE_KANJI": "segno.consts.MODE_KANJI",
    "سيجنو_كونستس_MODE_الفانوميريك": "segno.consts.MODE_ALPHANUMERIC",
    "سيجنو_كونستس_MODE_ستروكتوريد_ألحق": "segno.consts.MODE_STRUCTURED_APPEND",
    "سيجنو_كونستس_MODE_نوميريك": "segno.consts.MODE_NUMERIC",
    "سيجنو_كونستس_TYPE_DATA_DARK": "segno.consts.TYPE_DATA_DARK",
    "سيجنو_كونستس_TYPE_DATA_LIGHT": "segno.consts.TYPE_DATA_LIGHT",
    "سيجنو_كونستس_TYPE_QUIET_ZONE": "segno.consts.TYPE_QUIET_ZONE",
    "سيجنو_كونستس_TYPE_اليجنمينت_باتيرن_DARK": "segno.consts.TYPE_ALIGNMENT_PATTERN_DARK",
    "سيجنو_كونستس_TYPE_اليجنمينت_باتيرن_LIGHT": "segno.consts.TYPE_ALIGNMENT_PATTERN_LIGHT",
    "سيجنو_كونستس_TYPE_تيمينج_DARK": "segno.consts.TYPE_TIMING_DARK",
    "سيجنو_كونستس_TYPE_تيمينج_LIGHT": "segno.consts.TYPE_TIMING_LIGHT",
    "سيجنو_كونستس_TYPE_داركمودول": "segno.consts.TYPE_DARKMODULE",
    "سيجنو_كونستس_TYPE_سيباراتور": "segno.consts.TYPE_SEPARATOR",
    "سيجنو_كونستس_TYPE_فورمات_DARK": "segno.consts.TYPE_FORMAT_DARK",
    "سيجنو_كونستس_TYPE_فورمات_LIGHT": "segno.consts.TYPE_FORMAT_LIGHT",
    "سيجنو_كونستس_TYPE_فيرسيون_DARK": "segno.consts.TYPE_VERSION_DARK",
    "سيجنو_كونستس_TYPE_فيرسيون_LIGHT": "segno.consts.TYPE_VERSION_LIGHT",
    "سيجنو_كونستس_TYPE_فيندير_باتيرن_DARK": "segno.consts.TYPE_FINDER_PATTERN_DARK",
    "سيجنو_كونستس_TYPE_فيندير_باتيرن_LIGHT": "segno.consts.TYPE_FINDER_PATTERN_LIGHT",
    "سيجنو_كونستس_افتراضي_BYTE_ينكودينج": "segno.consts.DEFAULT_BYTE_ENCODING",
    "سيجنو_كونستس_الفانوميريك_CHARS": "segno.consts.ALPHANUMERIC_CHARS",
    "سيجنو_كونستس_فيرسيون_M1": "segno.consts.VERSION_M1",
    "سيجنو_كونستس_فيرسيون_M2": "segno.consts.VERSION_M2",
    "سيجنو_كونستس_فيرسيون_M3": "segno.consts.VERSION_M3",
    "سيجنو_كونستس_فيرسيون_M4": "segno.consts.VERSION_M4",
    "سيجنو_كونستس_فيرسيون_RANGE_01_09": "segno.consts.VERSION_RANGE_01_09",
    "سيجنو_كونستس_فيرسيون_RANGE_10_26": "segno.consts.VERSION_RANGE_10_26",
    "سيجنو_كونستس_فيرسيون_RANGE_27_40": "segno.consts.VERSION_RANGE_27_40",
    "سيجنو_وريتيرس_كريتور": "segno.writers.CREATOR",
}

IMPORT_MODULES = ['segno', 'segno.cli', 'segno.consts', 'segno.encoder', 'segno.helpers', 'segno.utils', 'segno.writers']
IMPORT_CHECK = r"(?<![\w.])(?:segno)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SEGNO_HELP = [
    "# segno - رموز QR",
]

_SEGNO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _segno_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SEGNO_CONSTS:
        return SEGNO_CONSTS[word]
    if word in SEGNO_FUNCS:
        return SEGNO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SEGNO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SEGNO_TOKEN.sub(_segno_replace, text)

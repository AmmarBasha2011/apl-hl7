"""مولّد تلقائياً — مكتبة hl7 لـ APL.

مكتبة hl7 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hl7، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HL7_FUNCS = {
    "هل_7_اكسيسور_اكسيسور": "hl7.accessor.Accessor",
    "هل_7_اكسيسور_اكسيسور_بارس_مفتاح": "hl7.accessor.Accessor.parse_key",
    "هل_7_بارسير_إنشاء_بارس_بلان": "hl7.parser.create_parse_plan",
    "هل_7_بارسير_بارس": "hl7.parser.parse",
    "هل_7_بارسير_بارس_باتش": "hl7.parser.parse_batch",
    "هل_7_بارسير_بارس_ملف": "hl7.parser.parse_file",
    "هل_7_بارسير_بارس_هل_7": "hl7.parser.parse_hl7",
    "هل_7_داتاتيبيس_بارس_تاريخ_ووقت": "hl7.datatypes.parse_datetime",
    "هل_7_كلينت_MLLP_استثناء": "hl7.client.MLLPException",
    "هل_7_كلينت_MLLP_كلينت": "hl7.client.MLLPClient",
    "هل_7_كلينت_MLLP_كلينت_أغلق": "hl7.client.MLLPClient.close",
    "هل_7_كلينت_MLLP_كلينت_سيند": "hl7.client.MLLPClient.send",
    "هل_7_كلينت_MLLP_كلينت_سيند_ميساج": "hl7.client.MLLPClient.send_message",
    "هل_7_كلينت_اقرأ_تدفق": "hl7.client.read_stream",
    "هل_7_كلينت_اقرأ_لوس": "hl7.client.read_loose",
    "هل_7_كلينت_ستداوت": "hl7.client.stdout",
    "هل_7_كلينت_ستدير": "hl7.client.stderr",
    "هل_7_كلينت_ستدين": "hl7.client.stdin",
    "هل_7_كلينت_ملب_سيند": "hl7.client.mllp_send",
    "هل_7_كونتينيرس_باتش": "hl7.containers.Batch",
    "هل_7_كونتينيرس_باتش_إنشاء_تريلير": "hl7.containers.Batch.create_trailer",
    "هل_7_كونتينيرس_باتش_إنشاء_هيدير": "hl7.containers.Batch.create_header",
    "هل_7_كونتينيرس_تسلسل": "hl7.containers.Sequence",
    "هل_7_كونتينيرس_ريبيتيتيون": "hl7.containers.Repetition",
    "هل_7_كونتينيرس_سيجمينت": "hl7.containers.Segment",
    "هل_7_كونتينيرس_سيجمينت_اسيجن_فيلد": "hl7.containers.Segment.assign_field",
    "هل_7_كونتينيرس_سيجمينت_يكستراكت_فيلد": "hl7.containers.Segment.extract_field",
    "هل_7_كونتينيرس_فاكتوري": "hl7.containers.Factory",
    "هل_7_كونتينيرس_فيلد": "hl7.containers.Field",
    "هل_7_كونتينيرس_كومبونينت": "hl7.containers.Component",
    "هل_7_كونتينيرس_كونتينير": "hl7.containers.Container",
    "هل_7_كونتينيرس_كونتينير_إنشاء_باتش": "hl7.containers.Container.create_batch",
    "هل_7_كونتينيرس_كونتينير_إنشاء_ريبيتيتيون": "hl7.containers.Container.create_repetition",
    "هل_7_كونتينيرس_كونتينير_إنشاء_سيجمينت": "hl7.containers.Container.create_segment",
    "هل_7_كونتينيرس_كونتينير_إنشاء_فيلد": "hl7.containers.Container.create_field",
    "هل_7_كونتينيرس_كونتينير_إنشاء_كومبونينت": "hl7.containers.Container.create_component",
    "هل_7_كونتينيرس_كونتينير_إنشاء_ملف": "hl7.containers.Container.create_file",
    "هل_7_كونتينيرس_كونتينير_إنشاء_ميساج": "hl7.containers.Container.create_message",
    "هل_7_كونتينيرس_ملف": "hl7.containers.File",
    "هل_7_كونتينيرس_ملف_إنشاء_تريلير": "hl7.containers.File.create_trailer",
    "هل_7_كونتينيرس_ملف_إنشاء_هيدير": "hl7.containers.File.create_header",
    "هل_7_كونتينيرس_ميساج": "hl7.containers.Message",
    "هل_7_كونتينيرس_ميساج_إنشاء_اك": "hl7.containers.Message.create_ack",
    "هل_7_كونتينيرس_ميساج_اسيجن_فيلد": "hl7.containers.Message.assign_field",
    "هل_7_كونتينيرس_ميساج_سيجمينت": "hl7.containers.Message.segment",
    "هل_7_كونتينيرس_ميساج_سيجمينتس": "hl7.containers.Message.segments",
    "هل_7_كونتينيرس_ميساج_ونيسكاب": "hl7.containers.Message.unescape",
    "هل_7_كونتينيرس_ميساج_يسكاب": "hl7.containers.Message.escape",
    "هل_7_كونتينيرس_ميساج_يكستراكت_فيلد": "hl7.containers.Message.extract_field",
    "هل_7_ملب_ستريمس_HL_7_تدفق_بروتوكول": "hl7.mllp.streams.HL7StreamProtocol",
    "هل_7_ملب_ستريمس_HL_7_تدفق_بروتوكول_كونيكتيون_ماد": "hl7.mllp.streams.HL7StreamProtocol.connection_made",
    "هل_7_ملب_ستريمس_HL_7_تدفق_ريدير": "hl7.mllp.streams.HL7StreamReader",
    "هل_7_ملب_ستريمس_HL_7_تدفق_ريدير_ريدميساج": "hl7.mllp.streams.HL7StreamReader.readmessage",
    "هل_7_ملب_ستريمس_HL_7_تدفق_وريتير": "hl7.mllp.streams.HL7StreamWriter",
    "هل_7_ملب_ستريمس_HL_7_تدفق_وريتير_وريتيميساج": "hl7.mllp.streams.HL7StreamWriter.writemessage",
    "هل_7_ملب_ستريمس_MLLP_تدفق_ريدير": "hl7.mllp.streams.MLLPStreamReader",
    "هل_7_ملب_ستريمس_MLLP_تدفق_ريدير_ريدبلوك": "hl7.mllp.streams.MLLPStreamReader.readblock",
    "هل_7_ملب_ستريمس_MLLP_تدفق_وريتير": "hl7.mllp.streams.MLLPStreamWriter",
    "هل_7_ملب_ستريمس_MLLP_تدفق_وريتير_وريتيبلوك": "hl7.mllp.streams.MLLPStreamWriter.writeblock",
    "هل_7_ملب_ستريمس_افتح_هل_7_كونيكتيون": "hl7.mllp.streams.open_hl7_connection",
    "هل_7_ملب_ستريمس_بدء_هل_7_سيرفير": "hl7.mllp.streams.start_hl7_server",
    "هل_7_ملب_يكسيبتيونس_ينفاليد_بلوك_خطأ": "hl7.mllp.exceptions.InvalidBlockError",
    "هل_7_وتيل_جينيرات_ميساج_كونترول_يد": "hl7.util.generate_message_control_id",
    "هل_7_وتيل_قسّم_ملف": "hl7.util.split_file",
    "هل_7_وتيل_ونيسكاب": "hl7.util.unescape",
    "هل_7_وتيل_يسباتش": "hl7.util.isbatch",
    "هل_7_وتيل_يسفيل": "hl7.util.isfile",
    "هل_7_وتيل_يسكاب": "hl7.util.escape",
    "هل_7_وتيل_يشل_7": "hl7.util.ishl7",
    "هل_7_يكسيبتيونس_HL_7_استثناء": "hl7.exceptions.HL7Exception",
    "هل_7_يكسيبتيونس_بارس_استثناء": "hl7.exceptions.ParseException",
    "هل_7_يكسيبتيونس_مالفورميد_باتش_استثناء": "hl7.exceptions.MalformedBatchException",
    "هل_7_يكسيبتيونس_مالفورميد_سيجمينت_استثناء": "hl7.exceptions.MalformedSegmentException",
    "هل_7_يكسيبتيونس_مالفورميد_ملف_استثناء": "hl7.exceptions.MalformedFileException",
}

HL7_CONSTS = {
    "هل_7_NULL": "hl7.NULL",
    "هل_7_كلينت_CR": "hl7.client.CR",
    "هل_7_كلينت_EB": "hl7.client.EB",
    "هل_7_كلينت_FF": "hl7.client.FF",
    "هل_7_كلينت_RECV_بوفير": "hl7.client.RECV_BUFFER",
    "هل_7_كلينت_SB": "hl7.client.SB",
    "هل_7_ملب_ستريمس_END_BLOCK": "hl7.mllp.streams.END_BLOCK",
    "هل_7_ملب_ستريمس_START_BLOCK": "hl7.mllp.streams.START_BLOCK",
    "هل_7_ملب_ستريمس_كارياج_ريتورن": "hl7.mllp.streams.CARRIAGE_RETURN",
}

IMPORT_MODULES = ['hl7', 'hl7.accessor', 'hl7.client', 'hl7.containers', 'hl7.datatypes', 'hl7.exceptions', 'hl7.mllp.exceptions', 'hl7.mllp.streams', 'hl7.parser', 'hl7.util']
IMPORT_CHECK = r"(?<![\w.])(?:hl7)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HL7_HELP = [
    "# hl7 - مكتبة hl7 للغة APL",
]

_HL7_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hl7_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HL7_CONSTS:
        return HL7_CONSTS[word]
    if word in HL7_FUNCS:
        return HL7_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HL7_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HL7_TOKEN.sub(_hl7_replace, text)

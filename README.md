Last updated: 2026-12-04

# مكتبة hl7 للغة APL

مكتبة hl7 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `hl7`.

## التثبيت

```
عمار مكتبة تحميل hl7
```

أو من داخل مشروعك:

```apl
استورد hl7
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `hl7`، فلازم تكون متسطبة:

```
pip install hl7
```

## الكلمات اللي بتضيفها

**83 عنصراً عربياً** (الدوال: 74، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هل_7_اكسيسور_اكسيسور` | `hl7.accessor.Accessor` | دالة |
| `هل_7_اكسيسور_اكسيسور_بارس_مفتاح` | `hl7.accessor.Accessor.parse_key` | دالة |
| `هل_7_بارسير_إنشاء_بارس_بلان` | `hl7.parser.create_parse_plan` | دالة |
| `هل_7_بارسير_بارس` | `hl7.parser.parse` | دالة |
| `هل_7_بارسير_بارس_باتش` | `hl7.parser.parse_batch` | دالة |
| `هل_7_بارسير_بارس_ملف` | `hl7.parser.parse_file` | دالة |
| `هل_7_بارسير_بارس_هل_7` | `hl7.parser.parse_hl7` | دالة |
| `هل_7_داتاتيبيس_بارس_تاريخ_ووقت` | `hl7.datatypes.parse_datetime` | دالة |
| `هل_7_كلينت_MLLP_استثناء` | `hl7.client.MLLPException` | دالة |
| `هل_7_كلينت_MLLP_كلينت` | `hl7.client.MLLPClient` | دالة |
| `هل_7_كلينت_MLLP_كلينت_أغلق` | `hl7.client.MLLPClient.close` | دالة |
| `هل_7_كلينت_MLLP_كلينت_سيند` | `hl7.client.MLLPClient.send` | دالة |
| `هل_7_كلينت_MLLP_كلينت_سيند_ميساج` | `hl7.client.MLLPClient.send_message` | دالة |
| `هل_7_كلينت_اقرأ_تدفق` | `hl7.client.read_stream` | دالة |
| `هل_7_كلينت_اقرأ_لوس` | `hl7.client.read_loose` | دالة |
| `هل_7_كلينت_ستداوت` | `hl7.client.stdout` | دالة |
| `هل_7_كلينت_ستدير` | `hl7.client.stderr` | دالة |
| `هل_7_كلينت_ستدين` | `hl7.client.stdin` | دالة |
| `هل_7_كلينت_ملب_سيند` | `hl7.client.mllp_send` | دالة |
| `هل_7_كونتينيرس_باتش` | `hl7.containers.Batch` | دالة |
| `هل_7_كونتينيرس_باتش_إنشاء_تريلير` | `hl7.containers.Batch.create_trailer` | دالة |
| `هل_7_كونتينيرس_باتش_إنشاء_هيدير` | `hl7.containers.Batch.create_header` | دالة |
| `هل_7_كونتينيرس_تسلسل` | `hl7.containers.Sequence` | دالة |
| `هل_7_كونتينيرس_ريبيتيتيون` | `hl7.containers.Repetition` | دالة |
| `هل_7_كونتينيرس_سيجمينت` | `hl7.containers.Segment` | دالة |
| `هل_7_كونتينيرس_سيجمينت_اسيجن_فيلد` | `hl7.containers.Segment.assign_field` | دالة |
| `هل_7_كونتينيرس_سيجمينت_يكستراكت_فيلد` | `hl7.containers.Segment.extract_field` | دالة |
| `هل_7_كونتينيرس_فاكتوري` | `hl7.containers.Factory` | دالة |
| `هل_7_كونتينيرس_فيلد` | `hl7.containers.Field` | دالة |
| `هل_7_كونتينيرس_كومبونينت` | `hl7.containers.Component` | دالة |
| `هل_7_كونتينيرس_كونتينير` | `hl7.containers.Container` | دالة |
| `هل_7_كونتينيرس_كونتينير_إنشاء_باتش` | `hl7.containers.Container.create_batch` | دالة |
| `هل_7_كونتينيرس_كونتينير_إنشاء_ريبيتيتيون` | `hl7.containers.Container.create_repetition` | دالة |
| `هل_7_كونتينيرس_كونتينير_إنشاء_سيجمينت` | `hl7.containers.Container.create_segment` | دالة |
| `هل_7_كونتينيرس_كونتينير_إنشاء_فيلد` | `hl7.containers.Container.create_field` | دالة |
| `هل_7_كونتينيرس_كونتينير_إنشاء_كومبونينت` | `hl7.containers.Container.create_component` | دالة |
| `هل_7_كونتينيرس_كونتينير_إنشاء_ملف` | `hl7.containers.Container.create_file` | دالة |
| `هل_7_كونتينيرس_كونتينير_إنشاء_ميساج` | `hl7.containers.Container.create_message` | دالة |
| `هل_7_كونتينيرس_ملف` | `hl7.containers.File` | دالة |
| `هل_7_كونتينيرس_ملف_إنشاء_تريلير` | `hl7.containers.File.create_trailer` | دالة |
| `هل_7_كونتينيرس_ملف_إنشاء_هيدير` | `hl7.containers.File.create_header` | دالة |
| `هل_7_كونتينيرس_ميساج` | `hl7.containers.Message` | دالة |
| `هل_7_كونتينيرس_ميساج_إنشاء_اك` | `hl7.containers.Message.create_ack` | دالة |
| `هل_7_كونتينيرس_ميساج_اسيجن_فيلد` | `hl7.containers.Message.assign_field` | دالة |
| `هل_7_كونتينيرس_ميساج_سيجمينت` | `hl7.containers.Message.segment` | دالة |
| `هل_7_كونتينيرس_ميساج_سيجمينتس` | `hl7.containers.Message.segments` | دالة |
| `هل_7_كونتينيرس_ميساج_ونيسكاب` | `hl7.containers.Message.unescape` | دالة |
| `هل_7_كونتينيرس_ميساج_يسكاب` | `hl7.containers.Message.escape` | دالة |
| `هل_7_كونتينيرس_ميساج_يكستراكت_فيلد` | `hl7.containers.Message.extract_field` | دالة |
| `هل_7_ملب_ستريمس_HL_7_تدفق_بروتوكول` | `hl7.mllp.streams.HL7StreamProtocol` | دالة |
| `هل_7_ملب_ستريمس_HL_7_تدفق_بروتوكول_كونيكتيون_ماد` | `hl7.mllp.streams.HL7StreamProtocol.connection_made` | دالة |
| `هل_7_ملب_ستريمس_HL_7_تدفق_ريدير` | `hl7.mllp.streams.HL7StreamReader` | دالة |
| `هل_7_ملب_ستريمس_HL_7_تدفق_ريدير_ريدميساج` | `hl7.mllp.streams.HL7StreamReader.readmessage` | دالة |
| `هل_7_ملب_ستريمس_HL_7_تدفق_وريتير` | `hl7.mllp.streams.HL7StreamWriter` | دالة |
| `هل_7_ملب_ستريمس_HL_7_تدفق_وريتير_وريتيميساج` | `hl7.mllp.streams.HL7StreamWriter.writemessage` | دالة |
| `هل_7_ملب_ستريمس_MLLP_تدفق_ريدير` | `hl7.mllp.streams.MLLPStreamReader` | دالة |
| `هل_7_ملب_ستريمس_MLLP_تدفق_ريدير_ريدبلوك` | `hl7.mllp.streams.MLLPStreamReader.readblock` | دالة |
| `هل_7_ملب_ستريمس_MLLP_تدفق_وريتير` | `hl7.mllp.streams.MLLPStreamWriter` | دالة |
| `هل_7_ملب_ستريمس_MLLP_تدفق_وريتير_وريتيبلوك` | `hl7.mllp.streams.MLLPStreamWriter.writeblock` | دالة |
| `هل_7_ملب_ستريمس_افتح_هل_7_كونيكتيون` | `hl7.mllp.streams.open_hl7_connection` | دالة |
| `هل_7_ملب_ستريمس_بدء_هل_7_سيرفير` | `hl7.mllp.streams.start_hl7_server` | دالة |
| `هل_7_ملب_يكسيبتيونس_ينفاليد_بلوك_خطأ` | `hl7.mllp.exceptions.InvalidBlockError` | دالة |
| `هل_7_وتيل_جينيرات_ميساج_كونترول_يد` | `hl7.util.generate_message_control_id` | دالة |
| `هل_7_وتيل_قسّم_ملف` | `hl7.util.split_file` | دالة |
| `هل_7_وتيل_ونيسكاب` | `hl7.util.unescape` | دالة |
| `هل_7_وتيل_يسباتش` | `hl7.util.isbatch` | دالة |
| `هل_7_وتيل_يسفيل` | `hl7.util.isfile` | دالة |
| `هل_7_وتيل_يسكاب` | `hl7.util.escape` | دالة |
| `هل_7_وتيل_يشل_7` | `hl7.util.ishl7` | دالة |
| `هل_7_يكسيبتيونس_HL_7_استثناء` | `hl7.exceptions.HL7Exception` | دالة |
| `هل_7_يكسيبتيونس_بارس_استثناء` | `hl7.exceptions.ParseException` | دالة |
| `هل_7_يكسيبتيونس_مالفورميد_باتش_استثناء` | `hl7.exceptions.MalformedBatchException` | دالة |
| `هل_7_يكسيبتيونس_مالفورميد_سيجمينت_استثناء` | `hl7.exceptions.MalformedSegmentException` | دالة |
| `هل_7_يكسيبتيونس_مالفورميد_ملف_استثناء` | `hl7.exceptions.MalformedFileException` | دالة |
| `هل_7_NULL` | `hl7.NULL` | ثابت |
| `هل_7_كلينت_CR` | `hl7.client.CR` | ثابت |
| `هل_7_كلينت_EB` | `hl7.client.EB` | ثابت |
| `هل_7_كلينت_FF` | `hl7.client.FF` | ثابت |
| `هل_7_كلينت_RECV_بوفير` | `hl7.client.RECV_BUFFER` | ثابت |
| `هل_7_كلينت_SB` | `hl7.client.SB` | ثابت |
| `هل_7_ملب_ستريمس_END_BLOCK` | `hl7.mllp.streams.END_BLOCK` | ثابت |
| `هل_7_ملب_ستريمس_START_BLOCK` | `hl7.mllp.streams.START_BLOCK` | ثابت |
| `هل_7_ملب_ستريمس_كارياج_ريتورن` | `hl7.mllp.streams.CARRIAGE_RETURN` | ثابت |

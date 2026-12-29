Last updated: 2026-12-06

# مكتبة nominal_streaming للغة APL

مكتبة nominal_streaming للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `nominal_streaming`.

## التثبيت

```
عمار مكتبة تحميل nominal_streaming
```

أو من داخل مشروعك:

```apl
استورد nominal_streaming
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `nominal_streaming`، فلازم تكون متسطبة:

```
pip install nominal-streaming
```

## الكلمات اللي بتضيفها

**29 عنصراً عربياً** (الدوال: 28، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نومينال_ستريمينج_نومينال_داتاسيت_تدفق_نومينال_داتاسيت_تدفق` | `nominal_streaming.nominal_dataset_stream.NominalDatasetStream` | دالة |
| `نومينال_ستريمينج_نومينال_داتاسيت_تدفق_نومينال_داتاسيت_تدفق_أغلق` | `nominal_streaming.nominal_dataset_stream.NominalDatasetStream.close` | دالة |
| `نومينال_ستريمينج_نومينال_داتاسيت_تدفق_نومينال_داتاسيت_تدفق_إلى_ملف` | `nominal_streaming.nominal_dataset_stream.NominalDatasetStream.to_file` | دالة |
| `نومينال_ستريمينج_نومينال_داتاسيت_تدفق_نومينال_داتاسيت_تدفق_إنشاء` | `nominal_streaming.nominal_dataset_stream.NominalDatasetStream.create` | دالة |
| `نومينال_ستريمينج_نومينال_داتاسيت_تدفق_نومينال_داتاسيت_تدفق_افتح` | `nominal_streaming.nominal_dataset_stream.NominalDatasetStream.open` | دالة |
| `نومينال_ستريمينج_نومينال_داتاسيت_تدفق_نومينال_داتاسيت_تدفق_ويث_كور_كونسومير` | `nominal_streaming.nominal_dataset_stream.NominalDatasetStream.with_core_consumer` | دالة |
| `نومينال_ستريمينج_نومينال_داتاسيت_تدفق_نومينال_داتاسيت_تدفق_ويث_ملف_فالباك` | `nominal_streaming.nominal_dataset_stream.NominalDatasetStream.with_file_fallback` | دالة |
| `نومينال_ستريمينج_نومينال_داتاسيت_تدفق_نومينال_داتاسيت_تدفق_ينابل_تسجيل` | `nominal_streaming.nominal_dataset_stream.NominalDatasetStream.enable_logging` | دالة |
| `نومينال_ستريمينج_نومينال_داتاسيت_تدفق_نومينال_داتاسيت_تدفق_ينكويوي` | `nominal_streaming.nominal_dataset_stream.NominalDatasetStream.enqueue` | دالة |
| `نومينال_ستريمينج_نومينال_داتاسيت_تدفق_نومينال_داتاسيت_تدفق_ينكويوي_باتش` | `nominal_streaming.nominal_dataset_stream.NominalDatasetStream.enqueue_batch` | دالة |
| `نومينال_ستريمينج_نومينال_داتاسيت_تدفق_نومينال_داتاسيت_تدفق_ينكويوي_ستروكت` | `nominal_streaming.nominal_dataset_stream.NominalDatasetStream.enqueue_struct` | دالة |
| `نومينال_ستريمينج_نومينال_داتاسيت_تدفق_نومينال_داتاسيت_تدفق_ينكويوي_عشري_اري` | `nominal_streaming.nominal_dataset_stream.NominalDatasetStream.enqueue_float_array` | دالة |
| `نومينال_ستريمينج_نومينال_داتاسيت_تدفق_نومينال_داتاسيت_تدفق_ينكويوي_فروم_قاموس` | `nominal_streaming.nominal_dataset_stream.NominalDatasetStream.enqueue_from_dict` | دالة |
| `نومينال_ستريمينج_نومينال_داتاسيت_تدفق_نومينال_داتاسيت_تدفق_ينكويوي_نص_اري` | `nominal_streaming.nominal_dataset_stream.NominalDatasetStream.enqueue_string_array` | دالة |
| `نومينال_ستريمينج_نومينال_سجل_تدفق_نومينال_سجل_تدفق` | `nominal_streaming.nominal_log_stream.NominalLogStream` | دالة |
| `نومينال_ستريمينج_نومينال_سجل_تدفق_نومينال_سجل_تدفق_أغلق` | `nominal_streaming.nominal_log_stream.NominalLogStream.close` | دالة |
| `نومينال_ستريمينج_نومينال_سجل_تدفق_نومينال_سجل_تدفق_إحصاءات` | `nominal_streaming.nominal_log_stream.NominalLogStream.stats` | دالة |
| `نومينال_ستريمينج_نومينال_سجل_تدفق_نومينال_سجل_تدفق_إلى_ملف` | `nominal_streaming.nominal_log_stream.NominalLogStream.to_file` | دالة |
| `نومينال_ستريمينج_نومينال_سجل_تدفق_نومينال_سجل_تدفق_إنشاء` | `nominal_streaming.nominal_log_stream.NominalLogStream.create` | دالة |
| `نومينال_ستريمينج_نومينال_سجل_تدفق_نومينال_سجل_تدفق_إيقاف_اكسيبتينج_وريتيس` | `nominal_streaming.nominal_log_stream.NominalLogStream.stop_accepting_writes` | دالة |
| `نومينال_ستريمينج_نومينال_سجل_تدفق_نومينال_سجل_تدفق_افتح` | `nominal_streaming.nominal_log_stream.NominalLogStream.open` | دالة |
| `نومينال_ستريمينج_نومينال_سجل_تدفق_نومينال_سجل_تدفق_فلوش` | `nominal_streaming.nominal_log_stream.NominalLogStream.flush` | دالة |
| `نومينال_ستريمينج_نومينال_سجل_تدفق_نومينال_سجل_تدفق_ويث_خيارات` | `nominal_streaming.nominal_log_stream.NominalLogStream.with_options` | دالة |
| `نومينال_ستريمينج_نومينال_سجل_تدفق_نومينال_سجل_تدفق_ويث_كور_كونسومير` | `nominal_streaming.nominal_log_stream.NominalLogStream.with_core_consumer` | دالة |
| `نومينال_ستريمينج_نومينال_سجل_تدفق_نومينال_سجل_تدفق_ويث_ملف_فالباك` | `nominal_streaming.nominal_log_stream.NominalLogStream.with_file_fallback` | دالة |
| `نومينال_ستريمينج_نومينال_سجل_تدفق_نومينال_سجل_تدفق_ينابل_تسجيل` | `nominal_streaming.nominal_log_stream.NominalLogStream.enable_logging` | دالة |
| `نومينال_ستريمينج_نومينال_سجل_تدفق_نومينال_سجل_تدفق_ينكويوي` | `nominal_streaming.nominal_log_stream.NominalLogStream.enqueue` | دالة |
| `نومينال_ستريمينج_نومينال_سجل_تدفق_نومينال_سجل_تدفق_ينكويوي_فروم_قاموس` | `nominal_streaming.nominal_log_stream.NominalLogStream.enqueue_from_dict` | دالة |
| `نومينال_ستريمينج_نومينال_داتاسيت_تدفق_TYPE_تشيكينج` | `nominal_streaming.nominal_dataset_stream.TYPE_CHECKING` | ثابت |

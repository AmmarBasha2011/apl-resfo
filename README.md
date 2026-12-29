Last updated: 2026-12-06

# مكتبة resfo للغة APL

مكتبة resfo للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `resfo`.

## التثبيت

```
عمار مكتبة تحميل resfo
```

أو من داخل مشروعك:

```apl
استورد resfo
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `resfo`، فلازم تكون متسطبة:

```
pip install resfo
```

## الكلمات اللي بتضيفها

**18 عنصراً عربياً** (الدوال: 18، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريسفو_أنواع_إلى_نب_نوع` | `resfo.types.to_np_type` | دالة |
| `ريسفو_أنواع_فروم_نب_دتيب` | `resfo.types.from_np_dtype` | دالة |
| `ريسفو_أنواع_ميس_نوع` | `resfo.types.MessType` | دالة |
| `ريسفو_أنواع_هل_تشاراكتير_نوع` | `resfo.types.is_character_type` | دالة |
| `ريسفو_أنواع_هل_فاليد_نوع` | `resfo.types.is_valid_type` | دالة |
| `ريسفو_اري_ينتري_ريس_اري` | `resfo.array_entry.ResArray` | دالة |
| `ريسفو_اري_ينتري_ريس_اري_اقرأ_اري` | `resfo.array_entry.ResArray.read_array` | دالة |
| `ريسفو_اري_ينتري_ريس_اري_اقرأ_طول` | `resfo.array_entry.ResArray.read_length` | دالة |
| `ريسفو_اري_ينتري_ريس_اري_اقرأ_كيورد` | `resfo.array_entry.ResArray.read_keyword` | دالة |
| `ريسفو_اري_ينتري_ريس_اري_اقرأ_نوع` | `resfo.array_entry.ResArray.read_type` | دالة |
| `ريسفو_اري_ينتري_ريس_اري_بارس` | `resfo.array_entry.ResArray.parse` | دالة |
| `ريسفو_اري_ينتري_ريس_اري_حدّث` | `resfo.array_entry.ResArray.update` | دالة |
| `ريسفو_فورمات_تشيك_كوريكت_نمط` | `resfo.format.check_correct_mode` | دالة |
| `ريسفو_فورمات_جلب_تدفق` | `resfo.format.get_stream` | دالة |
| `ريسفو_فورمات_جويس_فورمات` | `resfo.format.guess_format` | دالة |
| `ريسفو_فورمات_فورمات` | `resfo.format.Format` | دالة |
| `ريسفو_يرورس_ريسفو_اكتب_خطأ` | `resfo.errors.ResfoWriteError` | دالة |
| `ريسفو_يرورس_ريسفو_بارسينج_خطأ` | `resfo.errors.ResfoParsingError` | دالة |

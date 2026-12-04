# مكتبة bsdiff4 للغة APL

مكتبة bsdiff4 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `bsdiff4`.

## التثبيت

```
عمار مكتبة تحميل bsdiff4
```

أو من داخل مشروعك:

```apl
استورد bsdiff4
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `bsdiff4`، فلازم تكون متسطبة:

```
pip install bsdiff4
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 29، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بسديف_4_تيست` | `bsdiff4.test` | دالة |
| `بسديف_4_فورمات_اقرأ_باتش` | `bsdiff4.format.read_patch` | دالة |
| `بسديف_4_فورمات_اقرأ_بيانات` | `bsdiff4.format.read_data` | دالة |
| `بسديف_4_فورمات_اقرأ_يكساكت` | `bsdiff4.format.read_exact` | دالة |
| `بسديف_4_فورمات_اكتب_باتش` | `bsdiff4.format.write_patch` | دالة |
| `بسديف_4_فورمات_باتش` | `bsdiff4.format.patch` | دالة |
| `بسديف_4_فورمات_باك_كونترول_بلوك` | `bsdiff4.format.pack_control_block` | دالة |
| `بسديف_4_فورمات_باك_هيدير` | `bsdiff4.format.pack_header` | دالة |
| `بسديف_4_فورمات_تشيك_حجم` | `bsdiff4.format.check_size` | دالة |
| `بسديف_4_فورمات_ديف` | `bsdiff4.format.diff` | دالة |
| `بسديف_4_فورمات_فاليدات_كانونيكال` | `bsdiff4.format.validate_canonical` | دالة |
| `بسديف_4_فورمات_ملف_باتش` | `bsdiff4.format.file_patch` | دالة |
| `بسديف_4_فورمات_ملف_باتش_ينبلاك` | `bsdiff4.format.file_patch_inplace` | دالة |
| `بسديف_4_فورمات_ملف_ديف` | `bsdiff4.format.file_diff` | دالة |
| `بسديف_4_فورمات_نون_كانونيكال_خطأ` | `bsdiff4.format.NonCanonicalError` | دالة |
| `بسديف_4_فورمات_ونباك_كونترول_بلوك` | `bsdiff4.format.unpack_control_block` | دالة |
| `بسديف_4_فورمات_ونباك_هيدير` | `bsdiff4.format.unpack_header` | دالة |
| `بسديف_4_كلي_شو_باتش` | `bsdiff4.cli.show_patch` | دالة |
| `بسديف_4_كلي_شو_فيليسيزيس` | `bsdiff4.cli.show_filesizes` | دالة |
| `بسديف_4_كلي_شو_كونترول` | `bsdiff4.cli.show_control` | دالة |
| `بسديف_4_كلي_شو_هيدير` | `bsdiff4.cli.show_header` | دالة |
| `بسديف_4_كلي_مين_بسباتش_4` | `bsdiff4.cli.main_bspatch4` | دالة |
| `بسديف_4_كلي_مين_بسديف_4` | `bsdiff4.cli.main_bsdiff4` | دالة |
| `بسديف_4_كلي_هومان_بايتات` | `bsdiff4.cli.human_bytes` | دالة |
| `بسديف_4_كور_باتش` | `bsdiff4.core.patch` | دالة |
| `بسديف_4_كور_ديف` | `bsdiff4.core.diff` | دالة |
| `بسديف_4_كور_ديكود_صحيح_64` | `bsdiff4.core.decode_int64` | دالة |
| `بسديف_4_كور_سوفيكس_اري` | `bsdiff4.core.suffix_array` | دالة |
| `بسديف_4_كور_ينكود_صحيح_64` | `bsdiff4.core.encode_int64` | دالة |
| `بسديف_4_فورمات_MAGIC` | `bsdiff4.format.MAGIC` | ثابت |
| `بسديف_4_كور_بسديف4_فيرسيون` | `bsdiff4.core.BSDIFF4_VERSION` | ثابت |

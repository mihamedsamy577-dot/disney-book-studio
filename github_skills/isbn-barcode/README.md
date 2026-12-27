# ISBN & Barcode Skill

توليد ISBN وباركود لغلاف الكتاب الخلفي ل Amazon KDP Print.

**GitHub Connection:** Local skill
**Status:** Local ready

## Inputs
- book_title
- publisher_name (AI Publishing Agency)
- country_code
- book_format (paperback/hardcover/ebook)

## Outputs
- isbn_number.txt — رقم ISBN المولد
- barcode.png — باركود ISBN للغلاف الخلفي
- isbn_manifest.json — بيانات ISBN للتسجيل

## Pipeline Position
يُعمل قبل الطباعة الورقية، بعد print-layout
PYEOF
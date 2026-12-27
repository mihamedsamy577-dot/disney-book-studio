# Print Layout Skill

تنسيق الطباعة الورقية (Paperback/Hardcover) مع حدود الطباعة (bleed) ل Amazon KDP Print.

**GitHub Connection:** Local skill
**Status:** Local ready

## Inputs
- book_pdf (digital version)
- cover_pdf (wrap-around cover)
- trim_size (6x9, 8.5x8.5, etc.)
- page_count

## Outputs
- print_ready_interior.pdf — التنسيق الداخلي للطباعة الورقية
- print_ready_cover.pdf — الغلاف المطوي مع bleed
- print_specs.json — مواصفات الطباعة (أبعاد، dpi، هامش)

## Pipeline Position
يُعمل بعد pdf_assembly لطباعة النسخة الورقية
PYEOF
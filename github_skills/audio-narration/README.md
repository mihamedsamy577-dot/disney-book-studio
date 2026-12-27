# Audio Narration Skill

توليد صوت/podcast لكل قصة لكتاب صوتي (audiobook) لرفعها على Audible أو منصات الصوت.

**GitHub Connection:** Local skill
**Status:** Local ready

## Inputs
- story_text
- narrator_voice (male/female/child)
- language (ar/en)

## Outputs
- audio_chapters/ — ملفات صوتية لكل مشهد
- audiobook_manifest.json — قائمة الفصول والمدة الزمنية

## Pipeline Position
يمكن تشغيله بعد الانتهاء من القصة وقبل النشر على منصات الصوت
PYEOF
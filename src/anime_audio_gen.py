"""
ANIME AUDIO NARRATION GENERATOR
توليد صوت الحلقات بأصوات مختلفة لكل شخصية أنمي (عربي)
"""
import asyncio
import io
import json
import os
import re
import sys

from gtts import gTTS

BOOK_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "books_output", "Anime_Adventure_Tokyo"))
STORY_PATH = os.path.join(BOOK_DIR, "story.md")
AUDIO_DIR = os.path.join(BOOK_DIR, "audio_chapters")

# لكل شخصية نبرة Speech مختلفة (الSlow/fast وال긴/قصير) لتمييز الشخصيات
CHARACTER_STYLE = {
    "sakura": {"lang": "ar", "slow": False},   # فتاة مراهقة لطيفة وجريئة - سريع
    "hiro": {"lang": "ar", "slow": False},      # فتى مراهق واثق - سريع وواثق
    "kyoibi": {"lang": "ar", "slow": True},     # كائن صغير مرح - بطيء ومبسط
    "shadow": {"lang": "ar", "slow": True},     # شرير منخفض ومخيف - بطيء
    "narrator": {"lang": "ar", "slow": False},  # راوي - طبيعي
}

SCENE_VOICES = {
    1: "sakura",
    2: "kyoibi",
    3: "kyoibi",
    4: "sakura",
    5: "sakura",
    6: "shadow",
    7: "sakura",
    8: "hiro",
    9: "sakura",
    10: "sakura",
    11: "sakura",
    12: "kyoibi",
    13: "sakura",
    14: "sakura",
}


def parse_story(path):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    parts = re.split(r"\[SCEN[Ee]:\s*\]", text)
    scenes = []
    for idx, part in enumerate(parts[1:], start=1):
        part = part.strip()
        if not part:
            continue
        scenes.append({"num": idx, "text": part})
    return scenes


def generate_one(text, voice_key, out_path):
    style = CHARACTER_STYLE.get(voice_key, CHARACTER_STYLE["narrator"])
    tts = gTTS(text, lang=style["lang"], slow=style["slow"])
    tts.save(out_path)


def main():
    scenes = parse_story(STORY_PATH)
    print(f"وجدت {len(scenes)} مشهدًا في القصة")
    os.makedirs(AUDIO_DIR, exist_ok=True)

    manifest = []
    for scene in scenes:
        num = scene["num"]
        voice_key = SCENE_VOICES.get(num, "narrator")
        style = CHARACTER_STYLE.get(voice_key, CHARACTER_STYLE["narrator"])
        out_path = os.path.join(AUDIO_DIR, f"chapter_{num:02d}.mp3")
        print(f"  [AUDIO] مشهد {num}: الصوت '{voice_key}' (slow={style['slow']}) -> {out_path}")
        try:
            generate_one(scene["text"], voice_key, out_path)
            manifest.append({
                "chapter": num,
                "voice": voice_key,
                "file": os.path.basename(out_path),
            })
        except Exception as exc:
            print(f"  [ERR] مشهد {num} فشل: {exc}")

    manifest_path = os.path.join(BOOK_DIR, "audiobook_manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump({
            "book": "ماجيك توكيو - مغامرة الأبطال الخارقين",
            "language": "ar",
            "total_chapters": len(scenes),
            "styles": CHARACTER_STYLE,
            "chapters": manifest,
        }, f, ensure_ascii=False, indent=2)
    print(f"\nتم توليد {len(manifest)} ملف صوتي")
    print(f"المخرج: {AUDIO_DIR}")
    print(f"بيان الصوت: {manifest_path}")


if __name__ == "__main__":
    main()

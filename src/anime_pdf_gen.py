"""
ANIME BOOK PDF COMPILER
تجميع كتاب المانجا أنمي في PDF بنظام فول بليد (full bleed) 216x216 مم
"""
import json
import os
import re

from fpdf import FPDF

BOOK_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "books_output", "Anime_Adventure_Tokyo"))
STORY_PATH = os.path.join(BOOK_DIR, "story.md")
ILLUS_DIR = os.path.join(BOOK_DIR, "illustrations")
OUT_PDF = os.path.join(BOOK_DIR, "Anime_Adventure_Tokyo.pdf")


def clean_text(text):
    replacements = {
        "—": "--", "–": "-", "‘": "'", "’": "'",
        "“": '"', "”": '"', "…": "...", "\xa0": " ", "•": "*",
    }
    for k, v in replacements.items():
        text = text.replace(k, v)
    return text.encode("latin-1", "replace").decode("latin-1")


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


ARABIC_FONT = "C:/Windows/Fonts/arialuni.ttf"


def main():
    scenes = parse_story(STORY_PATH)
    print(f"عدد المشاهد: {len(scenes)}")

    pdf = FPDF(orientation="P", unit="mm", format=(216, 216))
    pdf.set_auto_page_break(auto=False)
    pdf.add_font("Arabic", "", ARABIC_FONT)

    # Title page (full-bleed cover)
    pdf.add_page()
    pdf.set_fill_color(20, 30, 60)  # dark Tokyo night
    pdf.rect(0, 0, 216, 216, style="F")
    pdf.set_font("Arabic", "", 26)
    pdf.set_text_color(255, 255, 255)
    pdf.set_xy(0, 95)
    pdf.cell(0, 15, "ماجيك توكيو", align="C")
    pdf.set_font("Arabic", "", 14)
    pdf.set_text_color(200, 200, 255)
    pdf.set_xy(0, 125)
    pdf.cell(0, 10, "مغامرة الأبطال الخارقين", align="C")
    pdf.set_font("Arabic", "", 12)
    pdf.set_xy(0, 155)
    pdf.cell(0, 10, "كتاب مصور للأطفال - شخصيات أنمي", align="C")

    # Story pages: full-bleed image on top, text at bottom
    for scene in scenes:
        if not scene["text"].strip():
            continue
        pdf.add_page()
        img_path = os.path.join(ILLUS_DIR, f"scene_{scene['num']:02d}.png")
        if os.path.exists(img_path) and os.path.getsize(img_path) > 5000:
            pdf.image(img_path, x=0, y=0, w=216, h=180)  # full-bleed image top
        pdf.set_xy(8, 185)
        pdf.set_font("Arabic", "", 12)
        pdf.set_text_color(30, 30, 30)
        pdf.multi_cell(200, 6, clean_text(scene["text"]), align="L")

    # Characters page
    pdf.add_page()
    pdf.set_fill_color(255, 248, 230)
    pdf.rect(0, 0, 216, 216, style="F")
    pdf.set_font("Arabic", "", 18)
    pdf.set_text_color(30, 30, 30)
    pdf.set_xy(0, 40)
    pdf.cell(0, 15, "الشخصيات", align="C")
    pdf.set_font("Arabic", "", 12)
    pdf.set_xy(0, 65)
    pdf.multi_cell(0, 7, clean_text(
        "- ساكورا: بطلة خارقة، صوت فتاة مراهقة لطيف وجريء\n"
        "- هيرو: بطل تقني، صوت فتى مراهق واثق وممتع\n"
        "- كيوبي: حارس النجوم، صوت كائن صغير مرح ومبسط\n"
        "- وحش الظلال: الشرير، صوت منخفض ومخيف مع همسات"
    ), align="C")

    pdf.output(OUT_PDF)
    print(f"تم إنشاء ملف PDF: {OUT_PDF} ({pdf.page_no()} صفحة)")


if __name__ == "__main__":
    main()

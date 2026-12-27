"""
ANIME ILLUSTRATION GENERATOR
توليد رسومات أنمي بأسلوب مانجا لكتب الأطفال
"""

import os
from PIL import Image, ImageDraw, ImageFont

BOOK_DIR = "C:/Users/pc03/Desktop/disney_book_studio/books_output/Anime_Adventure_Tokyo"
ILLUS_DIR = os.path.join(BOOK_DIR, "illustrations")

def get_font(size, bold=False):
    paths = [
        "C:/Windows/Fonts/comicbd.ttf" if bold else "C:/Windows/Fonts/comic.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
    ]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def draw_anime_eyes(draw, cx, cy, size=1.0, color=(255, 255, 255), pupil_color=(0, 0, 0), highlight=True):
    """أنمي عيون كبيرة 특징 الأنمي"""
    s = size
    # بياض العين
    draw.ellipse([cx-35*s, cy-20*s, cx-5*s, cy+20*s], fill=color, outline=(0,0,0), width=3)
    draw.ellipse([cx+5*s, cy-20*s, cx+35*s, cy+20*s], fill=color, outline=(0,0,0), width=3)
    # بؤبؤ العين
    draw.ellipse([cx-25*s, cy-12*s, cx-15*s, cy+12*s], fill=pupil_color)
    draw.ellipse([cx+15*s, cy-12*s, cx+25*s, cy+12*s], fill=pupil_color)
    if highlight:
        # بريق العين (أنمي ستايل)
        draw.ellipse([cx-28*s, cy-16*s, cx-22*s, cy-10*s], fill=(255,255,255))
        draw.ellipse([cx+22*s, cy-16*s, cx+28*s, cy-10*s], fill=(255,255,255))
        draw.ellipse([cx-20*s, cy-10*s, cx-16*s, cy-6*s], fill=(255,255,255))
        draw.ellipse([cx+16*s, cy-10*s, cx+20*s, cy-6*s], fill=(255,255,255))

def draw_sakura(draw, cx, cy, s=1.0, emotion="happy"):
    """ساكورا - بطلة أنمي بزي سحري وردي"""
    # الشعر الوردي الطويل
    draw.ellipse([cx-50*s, cy-60*s, cx+50*s, cy+40*s], fill=(255, 182, 193), outline=(219, 112, 147), width=4)
    draw.ellipse([cx-60*s, cy-40*s, cx-30*s, cy+10*s], fill=(255, 182, 193), outline=(219, 112, 147), width=4)
    draw.ellipse([cx+30*s, cy-40*s, cx+60*s, cy+10*s], fill=(255, 182, 193), outline=(219, 112, 147), width=4)

    # الوجه
    draw.ellipse([cx-35*s, cy-20*s, cx+35*s, cy+50*s], fill=(255, 220, 177), outline=(210, 180, 140), width=3)

    # العيون الكبيرة (أنمي ستايل)
    eye_color = (255, 105, 180) if emotion == "happy" else (255, 20, 147)
    draw_anime_eyes(draw, cx, cy-5*s, s, color=(255, 255, 255), pupil_color=eye_color)

    # الفم والابتسامة
    if emotion == "happy":
        draw.arc([cx-15*s, cy+20*s, cx+15*s, cy+40*s], 0, 180, fill=(219, 112, 147), width=4)
    elif emotion == "determined":
        draw.line([cx-12*s, cy+25*s, cx+12*s, cy+25*s], fill=(219, 112, 147), width=4)

    # الأنف الصغير
    draw.ellipse([cx-3*s, cy+10*s, cx+3*s, cy+16*s], fill=(255, 182, 193))

    # الزي السحري الوردي (فستان أنمي)
    draw.rectangle([cx-45*s, cy+50*s, cx+45*s, cy+130*s], fill=(255, 105, 180), outline=(219, 112, 147), width=4)
    draw.rectangle([cx-55*s, cy+50*s, cx-45*s, cy+90*s], fill=(255, 182, 193), outline=(219, 112, 147), width=3)  # كم
    draw.rectangle([cx+45*s, cy+50*s, cx+55*s, cy+90*s], fill=(255, 182, 193), outline=(219, 112, 147), width=3)  # كم

    # حزام السحر
    draw.rectangle([cx-35*s, cy+48*s, cx+35*s, cy+55*s], fill=(255, 215, 0), outline=(218, 165, 32), width=3)
    draw.ellipse([cx-5*s, cy+50*s, cx+5*s, cy+58*s], fill=(255, 215, 0))

    # القفازات الحمراء
    draw.rectangle([cx-50*s, cy+90*s, cx-30*s, cy+120*s], fill=(255, 0, 0), outline=(180, 0, 0), width=3)
    draw.rectangle([cx+30*s, cy+90*s, cx+50*s, cy+120*s], fill=(255, 0, 0), outline=(180, 0, 0), width=3)

    # الحذاء الأحمر
    draw.ellipse([cx-35*s, cy+120*s, cx-15*s, cy+145*s], fill=(220, 20, 60), outline=(150, 0, 30), width=3)
    draw.ellipse([cx+15*s, cy+120*s, cx+35*s, cy+145*s], fill=(220, 20, 60), outline=(150, 0, 30), width=3)

    # سحابة سحرية autourها
    if emotion == "happy":
        for i in range(6):
            ang = i * 60
            import math
            rx = cx + int(70*s * math.cos(ang * 3.14159 / 180))
            ry = cy + int(70*s * math.sin(ang * 3.14159 / 180))
            draw.ellipse([rx-10*s, ry-10*s, rx+10*s, ry+10*s], fill=(255, 182, 193, 128))

def draw_hiro(draw, cx, cy, s=1.0, emotion="confident"):
    """هيرو - فتى مراهق بزي تقني أزرق وقناع"""
    # الشعر الأسود الأشعث
    draw.ellipse([cx-45*s, cy-55*s, cx+45*s, cy+10*s], fill=(30, 30, 30), outline=(0,0,0), width=4)
    draw.ellipse([cx-55*s, cy-30*s, cx-25*s, cy+5*s], fill=(30, 30, 30), outline=(0,0,0), width=4)
    draw.ellipse([cx+25*s, cy-30*s, cx+55*s, cy+5*s], fill=(30, 30, 30), outline=(0,0,0), width=4)

    # الوجه
    draw.ellipse([cx-35*s, cy-15*s, cx+35*s, cy+45*s], fill=(240, 210, 180), outline=(210, 180, 140), width=3)

    # العيون
    draw_anime_eyes(draw, cx, cy-5*s, s, color=(200, 230, 255), pupil_color=(50, 100, 200))

    # القناع على العينين (أنمي ستايل)
    draw.rectangle([cx-40*s, cy-12*s, cx+40*s, cy+5*s], fill=(50, 100, 200), outline=(30, 60, 150), width=3)

    # الفم
    if emotion == "confident":
        draw.arc([cx-12*s, cy+18*s, cx+12*s, cy+32*s], 0, 180, fill=(180, 50, 50), width=3)

    # الأنف
    draw.ellipse([cx-2*s, cy+8*s, cx+2*s, cy+14*s], fill=(220, 190, 160))

    # الزي التقني الأزرق
    draw.rectangle([cx-45*s, cy+45*s, cx+45*s, cy+125*s], fill=(30, 100, 200), outline=(20, 60, 150), width=4)
    draw.rectangle([cx-55*s, cy+45*s, cx-45*s, cy+85*s], fill=(100, 150, 255), outline=(20, 60, 150), width=3)
    draw.rectangle([cx+45*s, cy+45*s, cx+55*s, cy+85*s], fill=(100, 150, 255), outline=(20, 60, 150), width=3)

    # شريط التقنية على الصدر
    draw.rectangle([cx-25*s, cy+52*s, cx+25*s, cy+60*s], fill=(255, 215, 0), outline=(218, 165, 32), width=3)
    draw.ellipse([cx-3*s, cy+55*s, cx+3*s, cy+63*s], fill=(0, 255, 0))

    # القفازات الزرقاء
    draw.rectangle([cx-50*s, cy+85*s, cx-30*s, cy+115*s], fill=(30, 100, 200), outline=(20, 60, 150), width=3)
    draw.rectangle([cx+30*s, cy+85*s, cx+50*s, cy+115*s], fill=(30, 100, 200), outline=(20, 60, 150), width=3)

    # الحذاء الأزرق الداكن
    draw.ellipse([cx-32*s, cy+115*s, cx-12*s, cy+140*s], fill=(20, 40, 100), outline=(10, 20, 60), width=3)
    draw.ellipse([cx+12*s, cy+115*s, cx+32*s, cy+140*s], fill=(20, 40, 100), outline=(10, 20, 60), width=3)

    # تأثيرات إلكترونية حوله
    if emotion == "confident":
        for i in range(5):
            bx = cx + (i-2)*25*s
            by = cy + 100*s + (i%2)*10*s
            draw.ellipse([bx-8*s, by-8*s, bx+8*s, by+8*s], outline=(0, 255, 255), width=3)

def draw_kyoibi(draw, cx, cy, s=1.0, emotion="cheerful"):
    """كيوبي - كائن صغير أزرق مثل القطة مع أجنحة"""
    # الجسم الأزرق الصغير
    draw.ellipse([cx-30*s, cy-15*s, cx+30*s, cy+35*s], fill=(135, 206, 250), outline=(70, 130, 180), width=4)

    # الرأس المستدير
    draw.ellipse([cx-35*s, cy-40*s, cx+35*s, cy-5*s], fill=(135, 206, 250), outline=(70, 130, 180), width=4)

    # الأذنين الكبيرتين
    draw.ellipse([cx-45*s, cy-55*s, cx-20*s, cy-25*s], fill=(135, 206, 250), outline=(70, 130, 180), width=3)
    draw.ellipse([cx+20*s, cy-55*s, cx+45*s, cy-25*s], fill=(135, 206, 250), outline=(70, 130, 180), width=3)

    # الأذنين الداخلية (وردي)
    draw.ellipse([cx-40*s, cy-50*s, cx-25*s, cy-30*s], fill=(255, 182, 193))
    draw.ellipse([cx+25*s, cy-50*s, cx+40*s, cy-30*s], fill=(255, 182, 193))

    # العيون الكبيرة اللامعة
    draw_anime_eyes(draw, cx, cy-25*s, s*0.8, color=(255, 255, 255), pupil_color=(255, 215, 0))

    # الفم الصغير
    if emotion == "cheerful":
        draw.arc([cx-8*s, cy-12*s, cx+8*s, cy-2*s], 0, 180, fill=(255, 105, 180), width=3)

    # الأنف الصغير
    draw.ellipse([cx-3*s, cy-20*s, cx+3*s, cy-15*s], fill=(255, 182, 193))

    # الأجنحة الزرقاء الصغيرة
    draw.ellipse([cx-45*s, cy-10*s, cx-20*s, cy+15*s], fill=(173, 216, 230), outline=(70, 130, 180), width=3)
    draw.ellipse([cx+20*s, cy-10*s, cx+45*s, cy+15*s], fill=(173, 216, 230), outline=(70, 130, 180), width=3)

    # الذيل
    draw.ellipse([cx+25*s, cy+25*s, cx+50*s, cy+45*s], fill=(135, 206, 250), outline=(70, 130, 180), width=3)

    # بريق سحري حوله
    if emotion == "cheerful":
        for i in range(4):
            bx = cx + (i-1)*20*s
            by = cy - 30*s + i*5*s
            draw.ellipse([bx-6*s, by-6*s, bx+6*s, by+6*s], fill=(255, 255, 255))

def draw_shadow_monster(draw, cx, cy, s=1.0, emotion="scary"):
    """وحوش الظلال - كائن داكن مخيف"""
    # الجسم الأسود الضخم
    draw.ellipse([cx-70*s, cy-30*s, cx+70*s, cy+80*s], fill=(30, 30, 40), outline=(0, 0, 0), width=5)
    draw.ellipse([cx-90*s, cy-10*s, cx-50*s, cy+50*s], fill=(40, 40, 50), outline=(0, 0, 0), width=4)  # ذراع
    draw.ellipse([cx+50*s, cy-10*s, cx+90*s, cy+50*s], fill=(40, 40, 50), outline=(0, 0, 0), width=4)  # ذراع

    # الرأس المستطيل الداكن
    draw.ellipse([cx-50*s, cy-60*s, cx+50*s, cy+10*s], fill=(20, 20, 30), outline=(0, 0, 0), width=5)

    # العيون الحمراء المضيئة
    draw.ellipse([cx-25*s, cy-30*s, cx-10*s, cy-15*s], fill=(255, 0, 0), outline=(100, 0, 0), width=3)
    draw.ellipse([cx+10*s, cy-30*s, cx+25*s, cy-15*s], fill=(255, 0, 0), outline=(100, 0, 0), width=3)
    draw.ellipse([cx-20*s, cy-25*s, cx-15*s, cy-20*s], fill=(255, 255, 255))
    draw.ellipse([cx+20*s, cy-25*s, cx+25*s, cy-20*s], fill=(255, 255, 255))

    #الفم العريض
    draw.arc([cx-30*s, cy+5*s, cx+30*s, cy+35*s], 0, 180, fill=(255, 0, 0), width=5)

    #الأنياب
    draw.polygon([(cx-5*s, cy+20*s), (cx+2*s, cy+35*s), (cx+5*s, cy+20*s)], fill=(255, 255, 255), outline=(0,0,0), width=2)
    draw.polygon([(cx-2*s, cy+20*s), (cx-5*s, cy+35*s), (cx-8*s, cy+20*s)], fill=(255, 255, 255), outline=(0,0,0), width=2)

    #التأثيرات الداكنة حوله
    if emotion == "scary":
        for i in range(6):
            ang = i * 60
            import math
            rx = cx + int(100*s * math.cos(ang * 3.14159 / 180))
            ry = cy + int(100*s * math.sin(ang * 3.14159 / 180))
            draw.ellipse([rx-15*s, ry-15*s, rx+15*s, ry+15*s], fill=(50, 50, 60))

def draw_tokyo_background(draw, w, h, time_of_day="night"):
    """خلفية توكيو - شوارع مضاءة بالأنوار النيون"""
    if time_of_day == "night":
        # سماء ليلية داكنة مع تدرج
        for y in range(h // 2):
            r = int(10 + (40 - 10) * (y / (h // 2)))
            g = int(10 + (30 - 10) * (y / (h // 2)))
            b = int(40 + (80 - 40) * (y / (h // 2)))
            draw.line([(0, y), (w, y)], fill=(r, g, b))

        # الشوارع
        draw.rectangle([0, h//2, w, h], fill=(40, 40, 50))

        #أبنية توكيو
        for i in range(6):
            x = 50 + i * 180
            bheight = 200 + (i % 3) * 100
            draw.rectangle([x-10, h//2 - bheight, x+10, h//2], fill=(60, 60, 70))
            draw.rectangle([x-20, h//2 - bheight, x+20, h//2 - bheight + 30], fill=(80, 80, 90))

            #نوافذ مضاءة
            for wy in range(3):
                wy_pos = h//2 - bheight + 50 + wy * 60
                draw.rectangle([x-12, wy_pos, x-6, wy_pos+30], fill=(255, 255, 150))
                draw.rectangle([x+6, wy_pos, x+12, wy_pos+30], fill=(255, 200, 100))

        #أ Neon Lights
        neon_colors = [(255, 0, 255), (0, 255, 255), (255, 255, 0), (255, 0, 0), (0, 255, 0)]
        for i in range(8):
            nx = 100 + i * 150
            ny = h//2 - 50 - (i%2)*30
            color = neon_colors[i % len(neon_colors)]
            draw.rectangle([nx, ny, nx+100, ny+15], fill=color)
            draw.rectangle([nx+5, ny-5, nx+95, ny+20], fill=color)

        #نجوم في السماء
        import random
        random.seed(42)
        for i in range(20):
            sx = random.randint(0, w)
            sy = random.randint(10, h//2 - 10)
            draw.ellipse([sx-2, sy-2, sx+2, sy+2], fill=(255, 255, 255))
    else:
        # خلفية نهارية مضيئة
        draw.rectangle([0, 0, w, h], fill=(135, 206, 235))
        draw.rectangle([0, h//2, w, h], fill=(124, 252, 0))

        #شمس
        draw.ellipse([w-150, 50, w-50, 150], fill=(255, 255, 0), outline=(255, 200, 0), width=4)

def generate_scene(scene_num, description, characters, bg_type="night"):
    """توليد رسم لأنمي لمشهد معين"""
    w, h = 2400, 1800
    img = Image.new("RGB", (w, h), (240, 248, 255))
    draw = ImageDraw.Draw(img)

    draw_tokyo_background(draw, w, h, bg_type)

    # رسم الشخصيات حسب المشهد
    for char in characters:
        if char["name"] == "sakura":
            emotion = char.get("emotion", "happy")
            draw_sakura(draw, char["x"], char["y"], s=char.get("size", 1.0), emotion=emotion)
        elif char["name"] == "hiro":
            emotion = char.get("emotion", "confident")
            draw_hiro(draw, char["x"], char["y"], s=char.get("size", 1.0), emotion=emotion)
        elif char["name"] == "kyoibi":
            emotion = char.get("emotion", "cheerful")
            draw_kyoibi(draw, char["x"], char["y"], s=char.get("size", 1.0), emotion=emotion)
        elif char["name"] == "shadow":
            emotion = char.get("emotion", "scary")
            draw_shadow_monster(draw, char["x"], char["y"], s=char.get("size", 1.0), emotion=emotion)

    # رقم المشهد
    font_num = get_font(32, bold=True)
    draw.text((w-150, h-80), f"Scene {scene_num}", font=font_num, fill=(255, 255, 255), anchor="rb")

    os.makedirs(ILLUS_DIR, exist_ok=True)
    out_path = os.path.join(ILLUS_DIR, f"scene_{scene_num:02d}.png")
    img.save(out_path, "PNG", quality=95)
    print(f"  [ANIME] Scene {scene_num}: {out_path}")
    return out_path

def main():
    print("=" * 60)
    print("ANIME MANGA ILLUSTRATION GENERATOR")
    print("أسلوب مانجا ياباني لشخصيات الأبطال الخارقين")
    print("=" * 60)

    scenes = [
        {
            "num": 1,
            "desc": "ساكورا في شوارع توكيو الليلية",
            "bg": "night",
            "chars": [
                {"name": "sakura", "x": 800, "y": 1000, "size": 1.2, "emotion": "happy"},
                {"name": "kyoibi", "x": 1100, "y": 950, "size": 0.8, "emotion": "cheerful"},
            ]
        },
        {
            "num": 2,
            "desc": "النجمة الساقطة وكيوبي يظهر",
            "bg": "night",
            "chars": [
                {"name": "sakura", "x": 900, "y": 1100, "size": 1.1, "emotion": "happy"},
                {"name": "kyoibi", "x": 1300, "y": 700, "size": 1.0, "emotion": "cheerful"},
            ]
        },
        {
            "num": 3,
            "desc": "كيوبو يعرض على ساكورا becoming بطلة",
            "bg": "night",
            "chars": [
                {"name": "sakura", "x": 850, "y": 1050, "size": 1.2, "emotion": "happy"},
                {"name": "kyoibi", "x": 1200, "y": 800, "size": 0.9, "emotion": "cheerful"},
            ]
        },
        {
            "num": 4,
            "desc": "ساكورا تتحول لزي سحري وردي",
            "bg": "night",
            "chars": [
                {"name": "sakura", "x": 900, "y": 1000, "size": 1.3, "emotion": "determined"},
            ]
        },
        {
            "num": 5,
            "desc": "ساكورا وهيرو يلتقيان في الشارع",
            "bg": "night",
            "chars": [
                {"name": "sakura", "x": 700, "y": 1000, "size": 1.2, "emotion": "happy"},
                {"name": "hiro", "x": 1300, "y": 1000, "size": 1.2, "emotion": "confident"},
            ]
        },
        {
            "num": 6,
            "desc": "وحوش الظلال في برج توكيو",
            "bg": "night",
            "chars": [
                {"name": "shadow", "x": 1200, "y": 900, "size": 1.4, "emotion": "scary"},
            ]
        },
        {
            "num": 7,
            "desc": "ساكورا تطلق سحر الورود",
            "bg": "night",
            "chars": [
                {"name": "sakura", "x": 800, "y": 950, "size": 1.3, "emotion": "determined"},
            ]
        },
        {
            "num": 8,
            "desc": "هيرو يطلق القنابل الإلكترونية",
            "bg": "night",
            "chars": [
                {"name": "hiro", "x": 1300, "y": 950, "size": 1.3, "emotion": "confident"},
            ]
        },
        {
            "num": 9,
            "desc": "قوس قزح من السحر الوردي والأزرق",
            "bg": "night",
            "chars": [
                {"name": "sakura", "x": 750, "y": 900, "size": 1.2, "emotion": "happy"},
                {"name": "hiro", "x": 1350, "y": 900, "size": 1.2, "emotion": "confident"},
            ]
        },
        {
            "num": 10,
            "desc": "الوحش يختفي ويصبح فراشات ضوئية",
            "bg": "night",
            "chars": [
                {"name": "sakura", "x": 900, "y": 1000, "size": 1.2, "emotion": "happy"},
                {"name": "kyoibi", "x": 1100, "y": 850, "size": 0.9, "emotion": "cheerful"},
            ]
        },
        {
            "num": 11,
            "desc": "سكان توكيو يشكرون الأبطال",
            "bg": "night",
            "chars": [
                {"name": "sakura", "x": 800, "y": 1000, "size": 1.2, "emotion": "happy"},
                {"name": "hiro", "x": 1200, "y": 1000, "size": 1.2, "emotion": "confident"},
            ]
        },
        {
            "num": 12,
            "desc": "كيوبو يعطي نصيحته الأخيرة",
            "bg": "night",
            "chars": [
                {"name": "sakura", "x": 850, "y": 1000, "size": 1.2, "emotion": "happy"},
                {"name": "kyoibi", "x": 1150, "y": 900, "size": 0.9, "emotion": "cheerful"},
            ]
        },
        {
            "num": 13,
            "desc": "ساكورا تلمس قلبها وتبتسم",
            "bg": "night",
            "chars": [
                {"name": "sakura", "x": 900, "y": 1000, "size": 1.3, "emotion": "happy"},
            ]
        },
        {
            "num": 14,
            "desc": "الأبطال يحرسان توكيو من برج توكيو",
            "bg": "night",
            "chars": [
                {"name": "sakura", "x": 800, "y": 900, "size": 1.3, "emotion": "determined"},
                {"name": "hiro", "x": 1300, "y": 900, "size": 1.3, "emotion": "confident"},
            ]
        },
    ]

    for scene in scenes:
        generate_scene(scene["num"], scene["desc"], scene["chars"], scene["bg"])

    print(f"\nGenerated {len(scenes)} anime illustrations")
    print(f"Output: {ILLUS_DIR}")

if __name__ == "__main__":
    main()
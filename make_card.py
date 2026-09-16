# -*- coding: utf-8 -*-
"""Генератор макета визитной карточки (PNG, 300 dpi) с QR-кодом.
Запуск:  python make_card.py
"""
import os
import segno
from PIL import Image, ImageDraw, ImageFont

URL = "https://schmdtt.github.io/resume/"
OUT = "assets/business-card.png"

# --- Размер: 90 x 50 мм при 300 dpi ---
DPI = 300
MM = DPI / 25.4
W, H = int(90 * MM), int(50 * MM)          # 1063 x 591

# --- Цвета (тёмная тема, синий/бирюза) ---
BG      = (15, 23, 42)      # #0f172a
CARD    = (17, 28, 48)      # #111c30
ACCENT  = (34, 211, 238)    # #22d3ee
ACCENT2 = (59, 130, 246)    # #3b82f6
TEXT    = (230, 237, 246)
MUTED   = (147, 164, 189)
WHITE   = (255, 255, 255)
QRDARK  = (11, 17, 32)

FONTS = r"C:\Windows\Fonts"
def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)

f_name   = font("segoeuib.ttf", 46)
f_name2  = font("segoeuib.ttf", 46)
f_role   = font("segoeui.ttf", 24)
f_label  = font("segoeui.ttf", 19)
f_value  = font("segoeuib.ttf", 24)
f_cap    = font("segoeui.ttf", 20)
f_mark   = font("seguisb.ttf", 22) if os.path.exists(os.path.join(FONTS, "seguisb.ttf")) else font("segoeuib.ttf", 22)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# Фоновый градиентный акцент (левая вертикальная полоса)
bar_w = 14
for y in range(H):
    t = y / H
    r = int(ACCENT[0] * (1 - t) + ACCENT2[0] * t)
    g = int(ACCENT[1] * (1 - t) + ACCENT2[1] * t)
    b = int(ACCENT[2] * (1 - t) + ACCENT2[2] * t)
    d.line([(0, y), (bar_w, y)], fill=(r, g, b))

PAD = 60
x = PAD

# --- Имя ---
d.text((x, 70), "Свешников Матвей", font=f_name, fill=TEXT)
d.text((x, 122), "Львович", font=f_name2, fill=TEXT)

# --- Должность ---
d.text((x, 188), "Python-разработчик", font=f_role, fill=ACCENT)
d.text((x, 218), "OSINT · кибербезопасность", font=f_role, fill=MUTED)

# --- Разделитель ---
d.line([(x, 268), (x + 430, 268)], fill=(34, 48, 74), width=2)

# --- Контакты ---
cy = 300
d.text((x, cy), "Телефон", font=f_label, fill=MUTED)
d.text((x, cy + 24), "+7 977 500-00-98", font=f_value, fill=TEXT)
d.text((x, cy + 78), "E-mail", font=f_label, fill=MUTED)
d.text((x, cy + 102), "flx566@yandex.ru", font=f_value, fill=TEXT)
d.text((x, cy + 156), "GitHub", font=f_label, fill=MUTED)
d.text((x, cy + 180), "github.com/schmdtt", font=f_value, fill=TEXT)

# --- QR-панель (белый скруглённый прямоугольник справа) ---
qr = segno.make(URL, error="h")
qr_px = 300
qr.save("assets/_qr_card.png", scale=10, border=0, dark="#0b1120", light="#ffffff")
qr_img = Image.open("assets/_qr_card.png").convert("RGB").resize((qr_px, qr_px), Image.NEAREST)

panel_pad = 26
panel_w = qr_px + panel_pad * 2
panel_h = qr_px + panel_pad * 2
panel_x = W - panel_w - PAD
panel_y = 70
d.rounded_rectangle(
    [panel_x, panel_y, panel_x + panel_w, panel_y + panel_h],
    radius=28, fill=WHITE
)
img.paste(qr_img, (panel_x + panel_pad, panel_y + panel_pad))

# --- Подпись под QR ---
cap = "Сканируйте, чтобы"
cap2 = "открыть резюме"
cw = d.textlength(cap, font=f_cap)
cw2 = d.textlength(cap2, font=f_cap)
cap_cx = panel_x + panel_w / 2
cap_y = panel_y + panel_h + 18
d.text((cap_cx - cw / 2, cap_y), cap, font=f_cap, fill=TEXT)
d.text((cap_cx - cw2 / 2, cap_y + 26), cap2, font=f_cap, fill=ACCENT)

img.save(OUT, dpi=(DPI, DPI))
os.remove("assets/_qr_card.png")
print("saved", OUT, img.size)

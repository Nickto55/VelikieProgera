# -*- coding: utf-8 -*-
"""Блок-схема алгоритма laba5 (INT 71h) — рисует PIL (matplotlib недоступен)."""
from PIL import Image, ImageDraw, ImageFont

S = 16                    # пикселей на условную единицу
X0, X1 = -2, 114
Y0, Y1 = 16, 162
W, H = (X1 - X0) * S, (Y1 - Y0) * S
img = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(img)

F10 = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 22)
F95 = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 21)
F11 = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 24)
FI10 = ImageFont.truetype("C:/Windows/Fonts/ariali.ttf", 22)
LW = 3


def px(x):
    return (x - X0) * S


def py(y):
    return (Y1 - y) * S


def rect(x, yc, h, text, w=52, fs=10):
    x0, y0, x1, y1 = px(x - w / 2), py(yc + h / 2), px(x + w / 2), py(yc - h / 2)
    d.rectangle([x0, y0, x1, y1], outline="black", width=LW)
    txt(px(x), (py(yc + h / 2) + py(yc - h / 2)) / 2, text, fs)


def oval(x, yc, text, w=28, h=6, fs=11):
    x0, y0, x1, y1 = px(x - w / 2), py(yc + h / 2), px(x + w / 2), py(yc - h / 2)
    d.rounded_rectangle([x0, y0, x1, y1], radius=45, outline="black", width=LW)
    txt(px(x), (py(yc + h / 2) + py(yc - h / 2)) / 2, text, fs)


def decision(x, yc, text, fs=10):
    dw, dh = 36, 12
    pts = [(px(x), py(yc + dh / 2)), (px(x + dw / 2), py(yc)),
           (px(x), py(yc - dh / 2)), (px(x - dw / 2), py(yc))]
    d.polygon(pts, outline="black", width=LW)
    txt(px(x), py(yc), text, fs)


def txt(cx, cy, text, fs=10):
    f = F11 if fs >= 11 else (F95 if fs < 10 else F10)
    lines = text.split("\n")
    bbox = [f.getbbox(t) for t in lines]
    lh = max(b[3] - b[1] for b in bbox) + 8
    total = lh * len(lines) - 8
    y = cy - total / 2
    for t in lines:
        d.text((cx, y), t, fill="black", font=f, anchor="ma")
        y += lh


def vline(x, y1, y2):
    d.line([px(x), py(y1), px(x), py(y2)], fill="black", width=LW)


def hline(x1, x2, y):
    d.line([px(x1), py(y), px(x2), py(y)], fill="black", width=LW)


def arrow(x1, y1, x2, y2):
    d.line([px(x1), py(y1), px(x2), py(y2)], fill="black", width=LW)
    import math
    ang = math.atan2(py(y2) - py(y1), px(x2) - px(x1))
    L = 16
    a1, a2 = ang + 2.6, ang - 2.6
    p1 = (px(x2) + L * math.cos(a1), py(y2) + L * math.sin(a1))
    p2 = (px(x2) + L * math.cos(a2), py(y2) + L * math.sin(a2))
    d.polygon([(px(x2), py(y2)), p1, p2], fill="black")


def dot(x, y):
    r = 9
    d.ellipse([px(x) - r, py(y) - r, px(x) + r, py(y) + r], fill="black")


def lbl(x, y, text, fs=10, ha="left"):
    f = FI10
    d.text((px(x), py(y)), text, fill="black", font=f,
           anchor={"left": "lm", "center": "mm", "right": "rm"}[ha])


CX = 38
DW, DH = 36, 12

# ---------- ось ----------
oval(CX, 156, "Начало")
arrow(CX, 153, CX, 151.7)

rect(CX, 147.5, 8, "old71 = getvect(0x71)\nсохранить стандартный вектор", fs=9.5)
arrow(CX, 143.5, CX, 142.7)

rect(CX, 138.5, 8, "setvect(0x71, vsync_isr)\nустановить собственный обработчик", fs=9.5)
arrow(CX, 134.5, CX, 134.2)

rect(CX, 130.5, 7, "count = 0;  t0 = тики BIOS (40:6C)")
dot(CX, 126)
arrow(CX, 127, CX, 126.4)
arrow(CX, 125.6, CX, 123.7)

# ---------- ромб 1 ----------
D1 = 117.5
decision(CX, D1, "Прошло ≥ 36 тиков\n(2 с) ?", fs=9.5)
hline(CX + DW / 2, 88, D1)
lbl((CX + DW / 2 + 88) / 2, D1 + 1.8, "нет", ha="center")
vline(88, D1, 126)
hline(88, CX, 126)

arrow(CX, D1 - DH / 2, CX, 110.2)
lbl(CX - 5, D1 - DH / 2 - 0.8, "да", ha="right")

rect(CX, 107, 6, "n = count; вывод частоты n/2, Гц", fs=9.5)
arrow(CX, 104, CX, 103.2)

# ---------- ромб 2 ----------
D2 = 97
decision(CX, D2, "n = 0 ?", fs=10)
hline(12, CX - DW / 2, D2)
lbl((12 + CX - DW / 2) / 2, D2 + 1.8, "да", ha="center")
arrow(12, D2, 12, 92.7)
rect(12, 89, 7, "Вывод сообщения:\nсигнал IRQ9 не поступает", w=24, fs=9)
vline(12, 85.5, 84)
hline(12, CX, 84)
dot(CX, 84)
arrow(CX, D2 - DH / 2, CX, 84.8)
lbl(CX + 1.5, 90, "нет")

rect(CX, 78, 6, "i = 0")
arrow(CX, 84, CX, 81.2)
arrow(CX, 75, CX, 72.7)

# ---------- ромб 3 ----------
D3 = 66.5
decision(CX, D3, "i < 10 ?", fs=10)
BX = 76
rect(BX, D3, 8, "int86(0x71):\nпрограммный вызов; i++", w=32, fs=9)
arrow(CX + DW / 2, D3, BX - 16, D3)
lbl((CX + DW / 2 + BX - 16) / 2, D3 + 1.8, "да", ha="center")
hline(BX + 16, 97, D3)
vline(97, D3, 73.3)
hline(97, CX, 73.3)
dot(CX, 73.3)
arrow(CX, 73.3, CX, 72.7)

arrow(CX, D3 - DH / 2, CX, 58.7)
lbl(CX + 2.5, D3 - DH / 2 - 0.8, "нет")

rect(CX, 55, 7, "Вывод count (проверка = 10)", fs=9.5)
arrow(CX, 51.5, CX, 49.2)

rect(CX, 45.5, 7, "setvect(0x71, old71)\nвосстановить вектор", fs=9.5)
arrow(CX, 42, CX, 39.7)

rect(CX, 36, 7, "Ожидание клавиши getch()")
arrow(CX, 32.5, CX, 29.7)

oval(CX, 26.5, "Конец")

out = "laba5/block_scheme.png"
img.save(out)
print("saved:", out, img.size)

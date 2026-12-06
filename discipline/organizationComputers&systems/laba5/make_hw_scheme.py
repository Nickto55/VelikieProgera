# -*- coding: utf-8 -*-
"""Структурная схема аппаратных средств для laba5 (IRQ9 -> INT 71h)."""
from PIL import Image, ImageDraw, ImageFont

W, H = 2400, 900
img = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(img)
FB = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 26)
FS = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 22)
FI = ImageFont.truetype("C:/Windows/Fonts/ariali.ttf", 20)
LW = 3


def box(x0, y0, x1, y1, title, lines, fill="#f4f4f4"):
    d.rounded_rectangle([x0, y0, x1, y1], radius=12, outline="black",
                        width=LW, fill=fill)
    cx = (x0 + x1) / 2
    d.text((cx, y0 + 40), title, fill="black", font=FB, anchor="ma")
    y = y0 + 96
    for t in lines:
        d.text((cx, y), t, fill="black", font=FS, anchor="ma")
        y += 34


def arrow(x0, x1, y, label=None):
    d.line([x0, y, x1 - 22, y], fill="black", width=LW)
    d.polygon([(x1, y), (x1 - 26, y - 12), (x1 - 26, y + 12)], fill="black")
    if label:
        d.text(((x0 + x1) / 2, y - 46), label, fill="black", font=FI,
               anchor="ms")


y = 430   # ось стрелок

box(30, 170, 300, 690, "ЭЛТ-монитор",
    ["Развертка луча:", "кадровая (верт.)", "и строчная (гор.)", "",
     "Обратный ход", "луча по кадру", "(V-Sync)"])

box(520, 130, 860, 730, "EGA/VGA-адаптер",
    ["Синхрогенератор", "и контроллер ЭЛТ:", "порты 3C0h-3DFh,", "регистр 3DAh",
     "(бит 3 = обратный", "ход луча по кадру)", "", "Генерация IRQ9", "по V-Sync"])

box(1080, 130, 1400, 730, "Контроллер 8259A",
    ["ведомая микросхема,", "порт команд A0h,", "маска IRQ9", "",
     "Прием запроса", "IRQ9, выдача", "номера прерывания", "71h"])

box(1620, 130, 1940, 730, "Контроллер 8259A",
    ["ведущая микросхема,", "порт команд 20h,", "линия каскада IRQ2", "",
     "Арбитраж", "приоритетов,", "сигнал INTR,", "прием INTA"])

box(2160, 90, 2380, 770, "Микропроцессор",
    ["8086/88:", "вход INTR", "", "циклы INTA,", "ТВП 0000:0000,",
     "вектор 71h ->", "ISR, IRET"])

arrow(300, 520, y, "сигнал V-Sync")
arrow(860, 1080, y, "запрос IRQ9")
arrow(1400, 1620, y, "сигнал INTR")
arrow(1940, 2160, y, "INTR / INTA")

# шина данных (номер прерывания) обратно к процессору
d.line([2160, 820, 1840, 820], fill="black", width=LW)
d.polygon([(2160, 820), (2134, 808), (2134, 832)], fill="black")
d.text((2000, 850), "шина данных", fill="black", font=FI, anchor="ma")

d.text((W / 2, 55), "Структурная схема аппаратных средств обработки прерывания "
       "обратного хода луча (IRQ9 → INT 71h)",
       fill="black", font=FB, anchor="ma")

out = "laba5/hw_scheme.png"
img.save(out)
print("saved:", out)

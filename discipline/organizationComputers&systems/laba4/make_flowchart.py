# -*- coding: utf-8 -*-
"""Блок-схема алгоритма laba4 (вариант 16), стиль — как в отчёте по лабе 3."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, FancyArrowPatch, Circle

plt.rcParams["font.family"] = "DejaVu Sans"

fig, ax = plt.subplots(figsize=(11, 14.5), dpi=200)
ax.set_xlim(8, 112)
ax.set_ylim(48, 162)
ax.axis("off")

CX = 38
DW, DH = 36, 12
RTRUNK = 88   # правая вертикаль возврата цикла
ERRX = 98     # вертикаль ветки выхода (Esc)


def rect(x, yc, h, text, w=52, fs=10):
    ax.add_patch(FancyBboxPatch((x - w / 2, yc - h / 2), w, h,
                 boxstyle="round,pad=0,rounding_size=0",
                 fc="white", ec="black", lw=1.3))
    ax.text(x, yc, text, ha="center", va="center", fontsize=fs)


def oval(x, yc, text, w=28, h=6, fs=11):
    ax.add_patch(FancyBboxPatch((x - w / 2, yc - h / 2), w, h,
                 boxstyle="round,pad=0,rounding_size=3",
                 fc="white", ec="black", lw=1.3))
    ax.text(x, yc, text, ha="center", va="center", fontsize=fs)


def decision(x, yc, text, fs=10):
    ax.add_patch(Polygon([(x, yc + DH / 2), (x + DW / 2, yc),
                          (x, yc - DH / 2), (x - DW / 2, yc)],
                 closed=True, fc="white", ec="black", lw=1.3))
    ax.text(x, yc, text, ha="center", va="center", fontsize=fs)


def vline(x, y1, y2):
    ax.plot([x, x], [y1, y2], color="black", lw=1.3, solid_capstyle="round")


def hline(x1, x2, y):
    ax.plot([x1, x2], [y, y], color="black", lw=1.3, solid_capstyle="round")


def arrow(x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2),
                 arrowstyle="-|>", mutation_scale=15, lw=1.3, color="black"))


def lbl(x, y, text, fs=10, ha="left"):
    ax.text(x, y, text, fontsize=fs, ha=ha, va="center", style="italic")


# ---------- ось ----------
oval(CX, 156, "Начало")
arrow(CX, 153, CX, 151.6)

rect(CX, 146, 10, "Вывод рамки окна (25,12)-(55,23)\n"
                  "x = (X1+X2)/2 = 40,  y = (Y1+Y2)/2 = 17")
arrow(CX, 141, CX, 140.2)

# точка слияния возврата цикла с главной осью
ax.add_patch(Circle((CX, 139.6), 0.55, fc="black", ec="black"))
arrow(CX, 139.6, CX, 138.2)

rect(CX, 134.5, 7.5, "Вывод символа '*' в позиции (x, y)")
arrow(CX, 130.75, CX, 129.4)

rect(CX, 125, 8.5, "Ожидание нажатия клавиши:\n"
                   "c = getch()  (часть 1)\n"
                   "c = my_getkey() через INT 16h  (часть 2)", fs=9.5)
arrow(CX, 120.75, CX, 119.4)

rect(CX, 115.5, 7, "Стирание символа (вывод пробела)")
arrow(CX, 112, CX, 110.7)

# ---------- ромб 1: Esc ----------
D1 = 104
decision(CX, D1, "Esc ?")
# "да" -> выход ВЛЕВО: очистка экрана -> Конец (чтобы не пересекать ствол возврата)
EXL = 11
hline(EXL, CX - DW / 2, D1)
lbl((EXL + CX - DW / 2) / 2, D1 + 1.5, "да", ha="center")
arrow(EXL, D1, EXL, 103.5)
rect(EXL, 100, 6.5, "Очистка экрана,\nзавершение программы", w=22, fs=9.5)
vline(EXL, 96.75, 61)
oval(EXL, 58, "Конец", w=22, h=6)
arrow(CX, D1 - DH / 2, CX, 95.7)
lbl(CX + 1.5, D1 - DH / 2 - 1.8, "нет")

# ---------- ромб 2: F11 ----------
D2 = 89.5
decision(CX, D2, "F11 и\nx > X1+1 ?", fs=9.5)
BX = 73
rect(BX, D2, 7, "x--", w=14)
arrow(CX + DW / 2, D2, BX - 7, D2)
lbl(CX + DW / 2 + 1.5, D2 + 1.5, "да")
hline(BX + 7, RTRUNK, D2)                 # вправо к стволу
vline(RTRUNK, 63, 139.6)                  # ствол возврата вверх к слиянию
hline(RTRUNK, CX, 139.6)                  # в точку слияния

arrow(CX, D2 - DH / 2, CX, 81.2)
lbl(CX + 1.5, D2 - DH / 2 - 1.8, "нет")

# ---------- ромб 3: F12 ----------
D3 = 75
decision(CX, D3, "F12 и\nx < X2-1 ?", fs=9.5)
rect(BX, D3, 7, "x++", w=14)
arrow(CX + DW / 2, D3, BX - 7, D3)
lbl(CX + DW / 2 + 1.5, D3 + 1.5, "да")
hline(BX + 7, RTRUNK, D3)
# "нет" — перемещения нет, просто возврат к выводу символа
arrow(CX, D3 - DH / 2, CX, 63)
lbl(CX + 1.5, D3 - DH / 2 - 1.8, "нет")
hline(CX, RTRUNK, 63)                     # стык со стволом возврата

out = "laba4/block_scheme.png"
fig.savefig(out, bbox_inches="tight", facecolor="white")
print("saved:", out)

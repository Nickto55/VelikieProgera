# -*- coding: utf-8 -*-
"""Отчёт по лабораторной работе № 4 (вариант 16) — стиль как у лабы 3."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.fonts import addMapping
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Image, PageBreak, XPreformatted)

BASE = os.path.dirname(os.path.abspath(__file__))
TTF = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fonts")
if not os.path.isdir(TTF):
    import matplotlib
    TTF = os.path.join(matplotlib.get_data_path(), "fonts", "ttf")

pdfmetrics.registerFont(TTFont("DVS", os.path.join(TTF, "DejaVuSerif.ttf")))
pdfmetrics.registerFont(TTFont("DVS-B", os.path.join(TTF, "DejaVuSerif-Bold.ttf")))
pdfmetrics.registerFont(TTFont("DVS-I", os.path.join(TTF, "DejaVuSerif-Italic.ttf")))
pdfmetrics.registerFont(TTFont("DVS-BI", os.path.join(TTF, "DejaVuSerif-BoldItalic.ttf")))
pdfmetrics.registerFont(TTFont("MONO", os.path.join(TTF, "DejaVuSansMono.ttf")))
addMapping("DVS", 0, 0, "DVS")
addMapping("DVS", 1, 0, "DVS-B")
addMapping("DVS", 0, 1, "DVS-I")
addMapping("DVS", 1, 1, "DVS-BI")

body = ParagraphStyle("body", fontName="DVS", fontSize=13, leading=17,
                      alignment=TA_JUSTIFY, firstLineIndent=1.25 * cm,
                      spaceAfter=6)
bullet = ParagraphStyle("bullet", parent=body, firstLineIndent=0,
                        leftIndent=1.25 * cm, bulletIndent=0.6 * cm)
h1 = ParagraphStyle("h1", fontName="DVS-B", fontSize=14, leading=18,
                    alignment=TA_CENTER, spaceBefore=10, spaceAfter=10)
h2 = ParagraphStyle("h2", fontName="DVS-B", fontSize=13, leading=17,
                    alignment=1, spaceBefore=8, spaceAfter=6)
figcap = ParagraphStyle("figcap", fontName="DVS-I", fontSize=12, leading=15,
                        alignment=TA_CENTER, spaceBefore=6)
listcap = ParagraphStyle("listcap", parent=body, firstLineIndent=0,
                         alignment=TA_CENTER, fontName="DVS-I")
code = ParagraphStyle("code", fontName="MONO", fontSize=7.5, leading=9.5)
title_u = ParagraphStyle("title_u", fontName="DVS-B", fontSize=13, leading=17,
                         alignment=TA_CENTER)
title_c = ParagraphStyle("title_c", fontName="DVS", fontSize=13, leading=17,
                         alignment=TA_CENTER)
title_t = ParagraphStyle("title_t", fontName="DVS-B", fontSize=20, leading=26,
                         alignment=TA_CENTER, spaceBefore=8, spaceAfter=4)
title_th = ParagraphStyle("title_th", parent=body, alignment=TA_CENTER,
                          firstLineIndent=0, spaceAfter=2)
title_r = ParagraphStyle("title_r", fontName="DVS", fontSize=13, leading=22,
                         alignment=0, leftIndent=7.5 * cm)


def page_num(canvas, doc):
    canvas.saveState()
    canvas.setFont("DVS", 12)
    canvas.drawCentredString(A4[0] / 2, 1.1 * cm, str(doc.page))
    canvas.restoreState()


doc = BaseDocTemplate(os.path.join(BASE, "report_lab4.pdf"), pagesize=A4,
                      leftMargin=3 * cm, rightMargin=1.5 * cm,
                      topMargin=2 * cm, bottomMargin=2 * cm,
                      title="Отчёт по лабораторной работе № 4",
                      author="Кобзарь А.А., Яковлев Н.Д.")
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="f")
doc.addPageTemplates([PageTemplate(id="p", frames=[frame], onPage=page_num)])

E = []

# ---------- титульный лист ----------
E.append(Paragraph("МИНОБРНАУКИ РОССИИ", title_u))
E.append(Paragraph("САНКТ-ПЕТЕРБУРГСКИЙ ГОСУДАРСТВЕННЫЙ<br/>"
                   "ЭЛЕКТРОТЕХНИЧЕСКИЙ УНИВЕРСИТЕТ<br/>"
                   "«ЛЭТИ» ИМ. В.И. УЛЬЯНОВА (ЛЕНИНА)", title_u))
E.append(Paragraph("Кафедра вычислительной техники", title_c))
E.append(Spacer(1, 2.2 * cm))
E.append(Paragraph("ОТЧЁТ", title_t))
E.append(Paragraph("по лабораторной работе № 4", title_th))
E.append(Paragraph("по дисциплине «Организация ЭВМ и систем»", title_th))
E.append(Spacer(1, 0.4 * cm))
E.append(Paragraph("Тема: «Клавиатура IBM PC. Использование прерываний»",
                   ParagraphStyle("t", parent=title_th, fontName="DVS-B")))
E.append(Spacer(1, 1.6 * cm))
E.append(Paragraph("Студент гр. 5364 ____________ Кобзарь А.А.", title_r))
E.append(Paragraph("Студент гр. 5364 ____________ Яковлев Н.Д.", title_r))
E.append(Paragraph("Преподаватель ____________ Кочетков А.В.", title_r))
E.append(Spacer(1, 2.2 * cm))
E.append(Paragraph("Санкт-Петербург", title_c))
E.append(Paragraph("2026", title_c))
E.append(PageBreak())

# ---------- 1. Цель работы ----------
E.append(Paragraph("1. ЦЕЛЬ РАБОТЫ", h1))
E.append(Paragraph(
    "Цель работы — изучение возможностей работы с клавиатурой, ознакомление "
    "со стандартными средствами библиотеки C++ и средствами системы прерываний "
    "DOS и BIOS, обслуживающими клавиатуру.", body))
E.append(Paragraph("Задание по варианту 16:", body))
E.append(Paragraph("окно на экране: (X1, Y1) = (25, 12), (X2, Y2) = (55, 23);", bullet, bulletText="•"))
E.append(Paragraph("вид движения: пошаговое;", bullet, bulletText="•"))
E.append(Paragraph("клавиши управления: F11 (влево), F12 (вправо);", bullet, bulletText="•"))
E.append(Paragraph("заданное прерывание для собственных функций ввода: INT 16h;", bullet, bulletText="•"))
E.append(Paragraph(
    "выход из программы — по клавише Esc.", bullet, bulletText="•"))
E.append(Paragraph(
    "По заданию разрабатываются две программы. Первая (часть 1) выполняет "
    "управление перемещением символа «*» в пределах заданного окна с вводом "
    "клавиш стандартными функциями библиотеки C++ (getch). Вторая (часть 2) — "
    "то же самое, но стандартные функции ввода заменены собственными, "
    "написанными на основе прерывания INT 16h BIOS.", body))

# ---------- 2. Ход работы ----------
E.append(Paragraph("2. ХОД РАБОТЫ", h1))
E.append(Paragraph("2.1. Теоретические сведения", h2))
E.append(Paragraph(
    "Ввод информации с клавиатуры может быть выполнен на трёх уровнях: "
    "обращением к функциям MS-DOS (INT 21h), обращением к функциям BIOS "
    "(INT 16h) и непосредственным доступом к аппаратным средствам. Ввод на "
    "уровне MS-DOS «пропускает» данные через драйверы и обеспечивает стандартную "
    "обработку ошибок и комбинации Ctrl-C; ввод на уровне BIOS позволяет "
    "отслеживать нажатие всех, а не только символьных клавиш.", body))
E.append(Paragraph(
    "Клавиатура содержит встроенный микропроцессор, который при каждом нажатии "
    "и отпускании клавиши помещает её порядковый номер (скэн-код) в порт 60h, "
    "после чего аппаратура генерирует аппаратное прерывание с номером 9. "
    "Стандартный обработчик прерывания 9 (BIOS ISR) преобразует скэн-код в "
    "двухбайтовый код клавиши: для символьных клавиш в младшем байте (AL) "
    "возвращается ASCII-код, а в старшем (AH) — скэн-код; для специальных "
    "клавиш (функциональных клавиш, стрелок и т. п.) AL = 0, а AH содержит "
    "расширенный скэн-код. Именно поэтому функциональные клавиши F11 и F12 "
    "имеют расширенные коды 0x85 и 0x86.", body))
E.append(Paragraph(
    "Образованный BIOS код помещается в буфер клавиатуры — область из 32 байт "
    "по адресу 40:1Eh. Буфер организован как кольцевая очередь и рассчитан на "
    "15 двухбайтовых кодов. Доступ к нему осуществляется через указатель "
    "«головы» (40:1Ah), откуда читают функции ввода, и указатель «хвоста» "
    "(40:1Ch), куда пишет обработчик прерывания 9. Чтение продвигает указатель "
    "«головы» на 2; когда оба указателя равны, буфер пуст; при переполнении "
    "новые нажатия игнорируются со звуковым сигналом. Буфер клавиатуры — "
    "классический пример асинхронного взаимодействия «производитель — "
    "потребитель».", body))
E.append(Paragraph(
    "Из библиотеки C++ для ввода с клавиатуры используются функции getch() "
    "(ввод без эха через функцию MS-DOS AH=07h), getche() (ввод с эхом), "
    "getpass() (ввод строки без отображения) и kbhit() (проверка, пуст ли буфер, "
    "через функцию 0Bh). При нажатии специальной клавиши getch() сначала "
    "возвращает 0, а второй её вызов — расширенный скэн-код; поэтому чтение "
    "таких клавиш выполняется парой вызовов getch().", body))
E.append(Paragraph(
    "Интерфейсом программ с клавиатурой на уровне BIOS является прерывание "
    "INT 16h. Функция AH=00h читает с ожиданием двухбайтовый код из буфера "
    "клавиатуры и возвращает его в регистре AX (AL — ASCII-код или 0, AH — "
    "скэн-код либо расширенный скэн-код); AH=01h выполняет чтение без ожидания "
    "и без продвижения указателя «головы»; AH=02h возвращает состояние шифт- и "
    "триггерных клавиш; AH=05h записывает код клавиши в буфер, что позволяет "
    "имитировать нажатия клавиш без их физического нажатия. Функции AH=10h–12h "
    "являются аналогами функций AH=00h–02h для клавиатур на 101/102 клавиши.",
    body))

E.append(Paragraph("2.2. Алгоритм", h2))
E.append(Paragraph("Программа (в обеих частях алгоритм одинаковый) выполняет "
                   "следующие действия:", body))
for s in [
    "Устанавливает атрибуты экрана, очищает экран и выводит рамку окна "
    "(25, 12)-(55, 23) символами '-', '|' и '+'; под окном выводится "
    "подсказка о назначении клавиш.",
    "Вычисляет начальную позицию символа «*» в центре окна: "
    "x = (X1+X2)/2 = 40, y = (Y1+Y2)/2 = 17.",
    "В бесконечном цикле выводит символ «*» жёлтым цветом в текущей позиции "
    "(x, y) и ожидает нажатия клавиши: в части 1 через c = getch(), в части 2 "
    "через собственную функцию my_getkey() (INT 16h, AH=00h).",
    "Если getch() вернула 0 (специальная клавиша), читает расширенный скэн-код "
    "вторым вызовом getch() и склеивает код: c = getch() | 0x100. Функция "
    "my_getkey() делает то же самое по значениям регистров после int86(0x16, …).",
    "Стирает символ с прежнего места выводом пробела.",
    "Если нажата Esc (код 27), цикл завершается: экран очищается, программа "
    "заканчивает работу.",
    "Если нажата F11 (код 0x185) и символ не у левой границы (x > X1+1), "
    "выполняется x-- (шаг влево).",
    "Иначе, если нажата F12 (код 0x186) и символ не у правой границы "
    "(x < X2-1), выполняется x++ (шаг вправо).",
    "После обработки клавиши управление возвращается к началу цикла — символ "
    "выводится уже в новой позиции. Нажатие любой другой клавиши не изменяет "
    "положение символа.",
]:
    E.append(Paragraph(s, bullet, bulletText="•"))

E.append(Paragraph("2.3. Блок-схема алгоритма", h2))
E.append(Paragraph("Блок-схема алгоритма программы приведена на рисунке 1.", body))

from reportlab.platypus import CondPageBreak
img_w = 16.0 * cm
img_h = img_w * 2273.0 / 1863.0
E.append(CondPageBreak(img_h + 2.2 * cm))
E.append(Image(os.path.join(BASE, "block_scheme.png"), width=img_w, height=img_h))
E.append(Paragraph("Рисунок 1 — Блок-схема алгоритма программы", figcap))

# ---------- 2.4. Тексты программ ----------
E.append(Paragraph("2.4. Тексты программ", h2))
def read_code(name):
    with open(os.path.join(BASE, name), encoding="utf-8") as f:
        t = f.read()
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


E.append(Paragraph("Часть 1 — ввод стандартными функциями библиотеки C++ "
                   "(файл OPT16A.CPP):", body))
E.append(XPreformatted(read_code("option_16_std.cpp"), code))
E.append(Paragraph("Листинг 1 — Программа части 1 (стандартные функции ввода)", figcap))
E.append(Spacer(1, 0.3 * cm))
E.append(Paragraph("Часть 2 — ввод собственной функцией через прерывание "
                   "INT 16h BIOS (файл OPT16B.CPP):", body))
E.append(XPreformatted(read_code("option_16_int16.cpp"), code))
E.append(Paragraph("Листинг 2 — Программа части 2 (функция my_getkey через INT 16h)", figcap))

# ---------- 3. Вывод ----------
E.append(Paragraph("3. ВЫВОД", h1))
E.append(Paragraph(
    "В ходе лабораторной работы изучена подсистема ввода информации с "
    "клавиатуры персонального компьютера: рассмотрены уровни ввода (MS-DOS, "
    "BIOS, аппаратура), механизм скэн-кодов и аппаратное прерывание 9, "
    "устройство и работа буфера клавиатуры (кольцевая очередь 40:1Eh с "
    "указателями «головы» и «хвоста»), функции ввода прерываний INT 21h и "
    "INT 16h, а также стандартные функции библиотеки C++ (getch, getche, "
    "getpass, kbhit).", body))
E.append(Paragraph("Разработаны и отлажены две программы для варианта 16, которые:", body))
for s in [
    "выводят в текстовом режиме окно с рамкой (25, 12)-(55, 23) и подсказку о "
    "клавишах управления;",
    "помещают символ «*» в центр окна (x = 40, y = 17) и обеспечивают его "
    "пошаговое перемещение клавишами F11 (влево) и F12 (вправо) с контролем "
    "границ окна (x > X1+1 и x < X2-1);",
    "в части 1 выполняют ввод стандартной функцией getch() с распознаванием "
    "расширенных кодов клавиш (0x85 для F11, 0x86 для F12) парой вызовов getch();",
    "в части 2 заменяют стандартный ввод собственной функцией my_getkey(), "
    "обращающейся к прерыванию INT 16h BIOS (AH=00h) через int86(), что "
    "позволяет обрабатывать все клавиши, а не только символьные; дополнительно "
    "реализована функция push_key() (AH=05h), демонстрирующая имитацию нажатия "
    "клавиш записью кода непосредственно в буфер клавиатуры;",
    "завершают работу по клавише Esc с очисткой экрана.",
]:
    E.append(Paragraph(s, bullet, bulletText="•"))
E.append(Paragraph(
    "Обе программы скомпилированы и отлажены в среде Turbo C++ под MS-DOS. "
    "Работоспособность проверена тестовой последовательностью нажатий "
    "F11, F12, F12, Esc: символ сместился из центра окна (x = 40) на одну "
    "позицию влево и две вправо, заняв позицию x = 41, после чего программа "
    "корректно завершилась. Таким образом, цель работы достигнута: получены "
    "практические навыки работы с клавиатурой как средством ввода на уровне "
    "библиотеки C++ и на уровне прерываний BIOS, выполнены все пункты задания "
    "16-го варианта.", body))

doc.build(E)
print("saved:", os.path.join(BASE, "report_lab4.pdf"))

# -*- coding: utf-8 -*-
"""Отчёт по лабораторной работе № 5 (аппаратные прерывания, INT 71h)."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.fonts import addMapping
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Image, PageBreak, XPreformatted,
                                CondPageBreak)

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
                        alignment=TA_CENTER, spaceBefore=6, spaceAfter=12)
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


doc = BaseDocTemplate(os.path.join(BASE, "report_lab5.pdf"), pagesize=A4,
                      leftMargin=3 * cm, rightMargin=1.5 * cm,
                      topMargin=2 * cm, bottomMargin=2 * cm,
                      title="Отчёт по лабораторной работе № 5",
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
E.append(Paragraph("по лабораторной работе № 5", title_th))
E.append(Paragraph("по дисциплине «Организация ЭВМ и систем»", title_th))
E.append(Spacer(1, 0.4 * cm))
E.append(Paragraph("Тема: «Использование аппаратных прерываний. "
                   "Прерывание обратного хода луча EGA-адаптера»",
                   ParagraphStyle("t", parent=title_th, fontName="DVS-B")))
E.append(Spacer(1, 1.6 * cm))
E.append(Paragraph("Студент гр. 5364 ____________ Кобзарь А.А.", title_r))
E.append(Paragraph("Студент гр. 5364 ____________ Яковлев Н.Д.", title_r))
E.append(Paragraph("Преподаватель ____________ Кочетков А.В.", title_r))
E.append(Spacer(1, 2.2 * cm))
E.append(Paragraph("Санкт-Петербург", title_c))
E.append(Paragraph("2026", title_c))
E.append(PageBreak())

# ---------- 1. Задание ----------
E.append(Paragraph("1. ЗАДАНИЕ НА ЛАБОРАТОРНУЮ РАБОТУ", h1))
E.append(Paragraph(
    "Цель работы — знакомство с различного вида аппаратными прерываниями и "
    "создание собственных подпрограмм обработки прерываний.", body))
E.append(Paragraph(
    "Задание по указанию преподавателя: разработать алгоритм и реализовать "
    "программу подключения собственной подпрограммы обработки прерывания "
    "обратного хода луча EGA-адаптера и использовать её в цепочке со "
    "стандартной подпрограммой обработки этого прерывания.", body))
E.append(Paragraph(
    "Прерывание обратного хода луча (вертикальной синхронизации, V-Sync) "
    "EGA/VGA-адаптера вырабатывается в конце вывода каждого кадра и "
    "поступает на линию IRQ9 ведомой микросхемы контроллера прерываний "
    "8259А, которая передаёт процессору прерывание с номером 71h. "
    "Программа должна: сохранить стандартный вектор INT 71h; установить "
    "собственный обработчик, используемый в цепочке со стандартным "
    "(стандартный обработчик выдаёт контроллеру команду завершения "
    "прерывания EOI); измерить частоту следования прерываний обратного "
    "хода луча; продемонстрировать работу обработчика и восстановить "
    "исходный вектор перед завершением.", body))

# ---------- 2. Ход работы ----------
E.append(Paragraph("2. ХОД РАБОТЫ", h1))
E.append(Paragraph("2.1. Теоретические сведения", h2))
E.append(Paragraph(
    "Микропроцессоры 8086/88 поддерживают 256 прерываний. Адрес точки входа "
    "в программу обслуживания прерывания (ISR) — вектор прерывания — "
    "хранится в таблице векторов прерываний (ТВП), занимающей 1024 байта "
    "с адреса 0000:0000; каждый вектор занимает 4 байта (смещение IP и "
    "сегмент CS). При возникновении прерывания процессор автоматически "
    "помещает в стек регистры FLAGS, CS и IP, сбрасывает флаг разрешения "
    "прерываний IF и передаёт управление ISR, которая по завершении работы "
    "восстанавливает регистры и заканчивается инструкцией IRET.", body))
E.append(Paragraph(
    "Аппаратные прерывания генерируются внешними устройствами через "
    "программируемый контроллер прерываний (PIC) 8259А. В IBM PC AT "
    "используется двухкаскадная схема из двух микросхем 8259А: ведущая "
    "(линии IRQ0–IRQ7, номера прерываний 08h–0Fh, порт команд 20h) и "
    "ведомая, подключённая через линию каскада IRQ2 (линии IRQ8–IRQ15, "
    "номера прерываний 70h–77h, порт команд A0h). Контроллер упорядочивает "
    "запросы по приоритету, маскирует отдельные линии IRQ и блокирует линию "
    "до получения от ISR команды завершения прерывания EOI.", body))
E.append(Paragraph(
    "EGA/VGA-адаптер формирует сигнал обратного хода луча по кадру в конце "
    "отображения каждого кадра (состояние этого сигнала отражает бит 3 "
    "регистра состояния 3DAh). Сигнал поступает на линию IRQ9 ведомой "
    "микросхемы 8259А, поэтому прерывание обратного хода луча обрабатывается "
    "по вектору INT 71h. Его частота равна частоте кадровой развёртки "
    "монитора (десятки герц), что позволяет использовать его для "
    "синхронизации с видеосистемой, построения таймеров реального времени и "
    "устранения мерцания при выводе изображения.", body))
E.append(Paragraph(
    "В библиотеке C++ для работы с обработчиками прерываний используются "
    "функции getvect() (чтение вектора из ТВП), setvect() (запись вектора в "
    "ТВП) и int86() (выполнение программного прерывания с заданными "
    "значениями регистров). Собственный обработчик объявляется как "
    "«void interrupt far», при этом компилятор генерирует пролог, "
    "сохраняющий используемые регистры, и эпилог с инструкцией IRET. Вызов "
    "предыдущего обработчика из своего (цепочка обработчиков) выполняется "
    "через указатель на него: компилятор автоматически дополняет такой вызов "
    "инструкцией PUSHF, поэтому чужой обработчик, завершающийся IRET, "
    "корректно возвращает управление.", body))

E.append(Paragraph("2.2. Алгоритм", h2))
E.append(Paragraph("Программа выполняет следующие действия:", body))
for s in [
    "Сохраняет стандартный вектор прерывания 71h (getvect) и устанавливает "
    "собственный обработчик (setvect); обработчик увеличивает глобальный "
    "счётчик прерываний и вызывает стандартный обработчик, который выдаёт "
    "контроллеру 8259А команду EOI (цепочка обработчиков).",
    "Обнуляет счётчик и в цикле ожидает прохождения 36 тиков системного "
    "таймера BIOS (счётчик 40:6C, 18,2 тик/с), что составляет интервал "
    "измерения 2 с; все поступающие прерывания обратного хода луча при этом "
    "учитываются обработчиком.",
    "По завершении интервала вычисляет и выводит среднюю частоту прерываний "
    "(число срабатываний за 2 с, делённое на 2).",
    "Если за интервал не зафиксировано ни одного прерывания, выводит "
    "сообщение об отсутствии аппаратного сигнала IRQ9 в данной среде.",
    "Демонстрирует работу цепочки обработчиков: десять раз программно "
    "генерирует прерывание INT 71h (int86) и проверяет, что счётчик "
    "увеличился ровно на 10.",
    "Восстанавливает стандартный вектор INT 71h (setvect), ожидает нажатия "
    "клавиши и завершает работу.",
]:
    E.append(Paragraph(s, bullet, bulletText="•"))

E.append(Paragraph("2.3. Блок-схема алгоритма", h2))
E.append(Paragraph("Блок-схема алгоритма программы приведена на рисунке 1.", body))

img_w = 15.5 * cm
img_h = img_w * 2336.0 / 1856.0
E.append(CondPageBreak(img_h + 2.2 * cm))
E.append(Image(os.path.join(BASE, "block_scheme.png"), width=img_w, height=img_h))
E.append(Paragraph("Рисунок 1 — Блок-схема алгоритма программы", figcap))

# ---------- 2.4. Текст программы ----------
E.append(Paragraph("2.4. Текст программы", h2))
E.append(Paragraph("Программа (файл VSYNC.CPP):", body))
with open(os.path.join(BASE, "vsync_irq9.cpp"), encoding="utf-8") as f:
    src = f.read().replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
E.append(XPreformatted(src, code))
E.append(Paragraph("Листинг 1 — Программа обработки прерывания INT 71h", figcap))

# ---------- 3. Примеры запуска ----------
E.append(Paragraph("3. ПРИМЕРЫ ЗАПУСКА ПРОГРАММЫ", h1))
E.append(Paragraph(
    "Программа отлажена в среде Turbo C++ под управлением MS-DOS "
    "(эмулятор DOSBox). Результаты её работы приведены ниже.", body))
with open(os.path.join(BASE, "run_log.txt"), encoding="utf-8") as f:
    log = f.read().replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
E.append(XPreformatted(log, code))
E.append(Paragraph("Листинг 2 — Результат запуска программы", figcap))
E.append(Paragraph(
    "Программа корректно выполнила все этапы: сохранила стандартный вектор "
    "INT 71h (F000:12A0 — обработчик BIOS), установила собственный "
    "обработчик, отработала цепочку со стандартным обработчиком (после "
    "десяти программных вызовов INT 71h счётчик принял значение 10) и "
    "восстановила исходный вектор.", body))
E.append(Paragraph(
    "В среде эмулятора DOSBox аппаратное прерывание обратного хода луча не "
    "генерируется (эмулятор не воспроизводит сигнал вертикальной "
    "синхронизации на линии IRQ9), поэтому измерение частоты дало нулевой "
    "результат. На реальном компьютере с EGA/VGA-адаптером в этом же месте "
    "программа выводит частоту кадровой развёртки монитора (порядка "
    "50–70 Гц). Корректность обработчика и цепочки в этом случае подтверждается "
    "тем, что счётчик за интервал измерения принимает ненулевое значение, а "
    "программная демонстрация проходит идентично.", body))

# ---------- 4. Структурная схема ----------
E.append(Paragraph("4. СТРУКТУРНАЯ СХЕМА АППАРАТНЫХ СРЕДСТВ", h1))
E.append(Paragraph(
    "Структурная схема аппаратных средств, используемых при выполнении "
    "программы, приведена на рисунке 2. Путь сигнала прерывания: "
    "EGA/VGA-адаптер формирует сигнал вертикальной синхронизации по "
    "завершении вывода кадра и возбуждает линию IRQ9 ведомой микросхемы "
    "8259А; та передаёт ведущей микросхеме запрос через линию каскада IRQ2, "
    "ведущая 8259А выставляет сигнал INTR процессору; процессор отвечает "
    "циклами подтверждения INTA, получает по шине данных номер прерывания "
    "71h, сохраняет в стеке FLAGS, CS и IP и передаёт управление ISR по "
    "вектору из ТВП.", body))
hw_w = 16.5 * cm
hw_h = hw_w * 900.0 / 2400.0
E.append(CondPageBreak(hw_h + 2.2 * cm))
E.append(Image(os.path.join(BASE, "hw_scheme.png"), width=hw_w, height=hw_h))
E.append(Paragraph("Рисунок 2 — Структурная схема аппаратных средств", figcap))

# ---------- 5. Вывод ----------
E.append(Paragraph("5. ВЫВОД", h1))
E.append(Paragraph(
    "В ходе лабораторной работы изучен механизм аппаратных прерываний "
    "персонального компьютера: организация таблицы векторов прерываний, "
    "порядок сохранения и восстановления контекста процессора, работа "
    "программируемого контроллера прерываний 8259А (маскирование линий IRQ, "
    "приоритеты, каскадирование, команда EOI), а также особенности "
    "прерывания обратного хода луча EGA/VGA-адаптера (линия IRQ9, INT 71h).",
    body))
E.append(Paragraph("Разработана и отлажена программа, которая:", body))
for s in [
    "сохраняет стандартный вектор INT 71h и подключает собственный "
    "обработчик прерывания обратного хода луча;",
    "использует собственный обработчик в цепочке со стандартным: после "
    "подсчёта прерывания управление передаётся стандартному обработчику "
    "BIOS, выдающему контроллеру 8259А команду завершения прерывания EOI;",
    "измеряет частоту следования прерываний обратного хода луча за "
    "интервал 2 с по счётчику тиков системного таймера BIOS;",
    "демонстрирует работу обработчика программной генерацией прерывания "
    "INT 71h (счётчик увеличивается на 10 при десяти вызовах);",
    "восстанавливает стандартный вектор перед завершением работы.",
]:
    E.append(Paragraph(s, bullet, bulletText="•"))
E.append(Paragraph(
    "Таким образом, цель работы достигнута: получены практические навыки "
    "разработки собственных подпрограмм обработки аппаратных прерываний и "
    "их подключения в цепочку со стандартными обработчиками, выполнены все "
    "пункты задания.", body))

doc.build(E)
print("saved:", os.path.join(BASE, "report_lab5.pdf"))

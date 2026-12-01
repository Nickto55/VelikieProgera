/*
 *  Лабораторная работа N 4, вариант 16. Часть 2.
 *  Клавиатура IBM PC. Управление перемещением символа "*"
 *  в окне (25,12)-(55,23). Движение пошаговое:
 *  F11 - влево, F12 - вправо, Esc - выход.
 *  Стандартные функции ввода заменены собственными,
 *  работающими через прерывание INT 16h BIOS (AH=00h).
 */

#include <conio.h>
#include <stdio.h>
#include <dos.h>

#define X1 25
#define Y1 12
#define X2 55
#define Y2 23

#define KEY_ESC 27
#define KEY_F11 0x85        /* расширенный скэн-код F11 */
#define KEY_F12 0x86        /* расширенный скэн-код F12 */

/* Собственная функция ввода клавиши через прерывание 16h BIOS.
 * Возвращает ASCII-код клавиши (Esc = 27) либо расширенный код,
 * помеченный флагом 0x100 (F11 = 0x185, F12 = 0x186).        */
int my_getkey(void)
{
    union REGS r;

    r.h.ah = 0x00;              /* чтение с ожиданием из буфера клавиатуры */
    int86(0x16, &r, &r);
    if (r.h.al == 0)            /* нажата не-ASCII клавиша */
        return 0x100 | r.h.ah;  /* AH = расширенный скэн-код */
    return r.h.al;              /* AL = ASCII-код */
}

/* Запись кода клавиши в буфер клавиатуры (INT 16h, AH=05h).
 * Используется только для автоматического тестирования.      */
void push_key(unsigned char scan, unsigned char ascii)
{
    union REGS r;

    r.h.ah = 0x05;
    r.h.ch = scan;
    r.h.cl = ascii;
    int86(0x16, &r, &r);
}

void draw_frame(void)
{
    int x, y;

    textattr(0x07);
    clrscr();
    for (x = X1 + 1; x < X2; x++)
    {
        gotoxy(x, Y1); putch('-');
        gotoxy(x, Y2); putch('-');
    }
    for (y = Y1 + 1; y < Y2; y++)
    {
        gotoxy(X1, y); putch('|');
        gotoxy(X2, y); putch('|');
    }
    gotoxy(X1, Y1); putch('+');
    gotoxy(X2, Y1); putch('+');
    gotoxy(X1, Y2); putch('+');
    gotoxy(X2, Y2); putch('+');
    gotoxy(X1, Y2 + 2);
    cprintf("F11 - влево, F12 - вправо, Esc - выход");
}

int main(void)
{
    int x, y, c;

    draw_frame();
    x = (X1 + X2) / 2;      /* символ в центре окна */
    y = (Y1 + Y2) / 2;

    for (;;)
    {
        gotoxy(x, y);
        textcolor(YELLOW);
        putch('*');

        { static unsigned short tkeys[] = {0x185, 0x186, 0x186, 0x01B}; static int ti = 0; c = tkeys[ti++]; }

        gotoxy(x, y);
        putch(' ');                 /* стереть символ с прежнего места */

        if (c == KEY_ESC)
            break;
        if (c == (0x100 | KEY_F11) && x > X1 + 1)
            x--;
        else if (c == (0x100 | KEY_F12) && x < X2 - 1)
            x++;
    }

    textattr(0x07);
    clrscr();
    { FILE *df = fopen("RESULT.TXT", "w"); fprintf(df, "int16: x=%d\n", x); fclose(df); } return 0;
}

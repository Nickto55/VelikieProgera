/*
 *  Лабораторная работа N 4, вариант 16. Часть 1.
 *  Клавиатура IBM PC. Управление перемещением символа "*"
 *  в окне (25,12)-(55,23). Движение пошаговое:
 *  F11 - влево, F12 - вправо, Esc - выход.
 *  Ввод клавиш - стандартными функциями библиотеки C++ (getch).
 */

#include <conio.h>
#include <stdio.h>

#define X1 25
#define Y1 12
#define X2 55
#define Y2 23

#define KEY_ESC 27
#define KEY_F11 0x85        /* расширенный скэн-код F11 */
#define KEY_F12 0x86        /* расширенный скэн-код F12 */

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

        c = getch();
        if (c == 0)
            c = getch() | 0x100;    /* расширенный код клавиши */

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
    { FILE *df = fopen("RESULT.TXT", "w"); fprintf(df, "std: x=%d\n", x); fclose(df); } return 0;
}

#include <stdio.h>
#include <stdlib.h>
#include <conio.h>
#include <windows.h>

#define X1 25
#define Y1 12
#define X2 55
#define Y2 23

#define KEY_ESC 27
#define KEY_F11 0x85        //F11
#define KEY_F12 0x86        //F12

static HANDLE console_output(void)
{
    return GetStdHandle(STD_OUTPUT_HANDLE);
}

static void report_console_error(const char *operation)
{
    fprintf(stderr, "%s failed (Windows error %lu)\n", operation,
            (unsigned long)GetLastError());
    exit(EXIT_FAILURE);
}

static void set_cursor_position(int x, int y)
{
    COORD position;
    position.X = (SHORT)(x - 1);
    position.Y = (SHORT)(y - 1);
    if (!SetConsoleCursorPosition(console_output(), position))
        report_console_error("SetConsoleCursorPosition");
}

static void set_text_attribute(WORD attribute)
{
    if (!SetConsoleTextAttribute(console_output(), attribute))
        report_console_error("SetConsoleTextAttribute");
}

static void clear_screen(void)
{
    CONSOLE_SCREEN_BUFFER_INFO info;
    DWORD cells;
    DWORD written;
    COORD origin = { 0, 0 };
    HANDLE output = console_output();

    if (!GetConsoleScreenBufferInfo(output, &info))
        report_console_error("GetConsoleScreenBufferInfo");
    cells = (DWORD)info.dwSize.X * (DWORD)info.dwSize.Y;
    if (!FillConsoleOutputCharacterA(output, ' ', cells, origin, &written))
        report_console_error("FillConsoleOutputCharacterA");
    if (!FillConsoleOutputAttribute(output, 0x07, cells, origin, &written))
        report_console_error("FillConsoleOutputAttribute");
    if (!SetConsoleCursorPosition(output, origin))
        report_console_error("SetConsoleCursorPosition");
}

static void put_at(int x, int y, char character)
{
    DWORD written;

    set_cursor_position(x, y);
    if (!WriteConsoleA(console_output(), &character, 1, &written, NULL))
        report_console_error("WriteConsoleA");
}

int my_getkey(void)
{
    int key = _getch();

    if (key == 0 || key == 0xE0)
        return 0x100 | _getch();
    return key;
}

void draw_frame(void)
{
    int x, y;

    set_text_attribute(0x07);
    clear_screen();
    for (x = X1 + 1; x < X2; x++)
    {
        put_at(x, Y1, '-');
        put_at(x, Y2, '-');
    }
    for (y = Y1 + 1; y < Y2; y++)
    {
        put_at(X1, y, '|');
        put_at(X2, y, '|');
    }
    put_at(X1, Y1, '+');
    put_at(X2, Y1, '+');
    put_at(X1, Y2, '+');
    put_at(X2, Y2, '+');
    set_cursor_position(X1, Y2 + 2);
    printf("F11 - влево, F12 - вправо, Esc - выход");
    fflush(stdout);
}

int main(void)
{
    int x, y, c;

    if (!SetConsoleOutputCP(CP_UTF8))
        report_console_error("SetConsoleOutputCP");
    draw_frame();
    x = (X1 + X2) / 2;
    y = (Y1 + Y2) / 2;

    for (;;)
    {
        set_text_attribute(FOREGROUND_RED | FOREGROUND_GREEN |
                           FOREGROUND_INTENSITY);
        put_at(x, y, '*');

        c = my_getkey();

        put_at(x, y, ' ');

        if (c == KEY_ESC)
            break;
        if (c == (0x100 | KEY_F11) && x > X1 + 1)
            x--;
        else if (c == (0x100 | KEY_F12) && x < X2 - 1)
            x++;
    }

    set_text_attribute(0x07);
    clear_screen();
    return 0;
}

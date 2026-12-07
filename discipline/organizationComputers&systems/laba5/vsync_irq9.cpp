#include <conio.h>
#include <stdio.h>
#include <dos.h>

#define VECT    0x71      

volatile unsigned long vsync_count = 0;   

void interrupt (far *old71)(...);

void interrupt far vsync_isr(void)
{
    vsync_count++;          
    (*old71)();
}

int main(void)
{
    union REGS r;
    unsigned long far *biostick;   
    unsigned long t0, n2s;
    int i;

    clrscr();
    printf("LAB 5. IRQ9 (INT 71h) - прерывание обратного хода луча EGA/VGA\n\n");

    old71 = getvect(VECT);
    printf("Стандартный вектор INT 71h: %04X:%04X\n", FP_SEG(old71), FP_OFF(old71));
    setvect(VECT, (void interrupt (far *)(...))vsync_isr);
    printf("Установлен собственный обработчик. Начальный счетчик = %lu\n\n",
           vsync_count);


    biostick = (unsigned long far *)MK_FP(0x40, 0x6C);
    vsync_count = 0;
    t0 = *biostick;
    while (*biostick - t0 < 36)
        ;
    n2s = vsync_count;
    printf("За 2 с получено прерываний: %lu\n", n2s);
    printf("Средняя частота обратного хода луча: %lu Гц (+/- 1)\n\n",
           n2s / 2);

    if (n2s == 0)
        printf("Внимание: аппаратный сигнал IRQ9 в данной среде не поступает\n"
               "(эмулятор не генерирует вертикальную синхронизацию).\n"
               "Демонстрация цепочки - программный вызов INT 71h:\n\n");


    printf("Программные вызовы INT 71h (10 штук)...\n");
    for (i = 0; i < 10; i++)
        int86(VECT, &r, &r);
    printf("После 10 вызовов счетчик = %lu (ожидается 10): %s\n\n",
           vsync_count, vsync_count == 10 ? "OK" : "ОШИБКА");


    setvect(VECT, old71);
    printf("Вектор INT 71h восстановлен: %04X:%04X\n", FP_SEG(old71), FP_OFF(old71));
    printf("Нажмите любую клавишу для выхода...\n");
    getch();
    return 0;
}

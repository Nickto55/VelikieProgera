// sin^3(x/2) - sqrt(x)

#include <graphics.h>
#include <stdio.h>
#include <math.h>
#include <conio.h>

#define PI 3.14159265358979323846

double X0 = PI / 2.0;        
double X1 = 12.0 * PI;     
double Ymin, Ymax;           
double Xmax, YmaxF;          

int PL, PT, PR, PB;          

double f(double x)
{
    double s = sin(x / 2.0);
    return s * s * s - sqrt(x);
}

double to_px(double x) { return PL + (x - X0) / (X1 - X0) * (PR - PL); }
double to_py(double y) { return PB - (y - Ymin) / (Ymax - Ymin) * (PB - PT); }

int main(void)
{
    int gd = DETECT, gm;
    int errcode, i, k;
    char buf[80];
    double x, y, step, margin;

    initgraph(&gd, &gm, "");
    errcode = graphresult();
    if (errcode != grOk)
    {
        printf("Graphics error: %s\n", grapherrormsg(errcode));
        return 1;
    }

    Ymin = Ymax = f(X0);
    Xmax = X0;
    YmaxF = Ymin;
    step = 0.001;
    for (x = X0; x <= X1; x += step)
    {
        y = f(x);
        if (y < Ymin) Ymin = y;
        if (y > Ymax) { Ymax = y; Xmax = x; YmaxF = y; }
    }
    margin = (Ymax - Ymin) * 0.08;   
    Ymin -= margin;
    Ymax += margin;

    PL = 80;
    PT = 80;
    PR = getmaxx() - 20;
    PB = getmaxy() - 50;

    setbkcolor(BLACK);
    cleardevice();
    setcolor(WHITE);
    rectangle(PL, PT, PR, PB);

    for (k = 1; k <= 12; k++)
    {
        x = k * PI;
        if (x < X0 - 1e-9) continue;
        line((int)to_px(x), PB, (int)to_px(x), PB + 5);
        sprintf(buf, "%.2f", x);
        outtextxy((int)to_px(x) - 14, PB + 8, buf);
    }
    /* засечка в начале интервала (pi/2) */
    line((int)to_px(X0), PT, (int)to_px(X0), PT - 5);
    sprintf(buf, "%.2f", X0);
    outtextxy((int)to_px(X0) - 14, PT - 14, buf);
    outtextxy(PR - 8, PB + 24, "X");

    for (i = 0; i <= 6; i++)
    {
        y = Ymin + i * (Ymax - Ymin) / 6.0;
        line(PL - 5, (int)to_py(y), PL, (int)to_py(y));
        sprintf(buf, "%.2f", y);
        outtextxy(PL - 48, (int)to_py(y) - 4, buf);
    }
    outtextxy(PL - 30, PT - 14, "Y");

    setcolor(LIGHTGREEN);
    moveto((int)to_px(X0), (int)to_py(f(X0)));
    step = (X1 - X0) / (PR - PL);     /* один шаг на пиксель */
    for (x = X0 + step; x <= X1; x += step)
        lineto((int)to_px(x), (int)to_py(f(x)));

    setcolor(YELLOW);
    circle((int)to_px(Xmax), (int)to_py(YmaxF), 4);
    line((int)to_px(Xmax) - 6, (int)to_py(YmaxF), (int)to_px(Xmax) + 6, (int)to_py(YmaxF));
    line((int)to_px(Xmax), (int)to_py(YmaxF) - 6, (int)to_px(Xmax), (int)to_py(YmaxF) + 6);
    outtextxy((int)to_px(Xmax) + 8, (int)to_py(YmaxF) - 4, "MAX");

    setfillstyle(SOLID_FILL, BLUE);
    bar(PL + 10, 12, PR - 10, 64);
    setcolor(WHITE);
    rectangle(PL + 10, 12, PR - 10, 64);

    setcolor(YELLOW);
    outtextxy(PL + 22, 22, "Variant 16:  y = sin^3(x/2) - sqrt(x)");
    sprintf(buf, "Interval: [%.4f; %.4f]", X0, X1);
    outtextxy(PL + 22, 36, buf);
    setcolor(WHITE);
    sprintf(buf, "MAX = %.4f   at x = %.4f", YmaxF, Xmax);
    outtextxy(PL + 22, 50, buf);

    getch();
    closegraph();
    return 0;
}

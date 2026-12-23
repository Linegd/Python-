import copy
import tkinter as t
import math
from copy import deepcopy
from tkinter import *
from tkinter import ttk
import random

Main = t.Tk()
MainS = [0,0,0,0,0,0,0,0,0,0,0,0]
W,H = 803,803
Size = 8
drawing = t.Canvas(Main,width = W,height = H)
drawing.pack()
Main.geometry(str(W) + "x" + str(H) + "+333+33")
Main.resizable(False,False)
drawing.create_rectangle(-1900, -1900, 1900, 1900, fill = "#000000")
def Create(X,Y,Ang = False):
    global MainS
    if Ang != False:
        return [drawing.create_rectangle(X * Size,Y * Size,(X + 1) * Size,(Y + 1) * Size,fill = "#007700",outline = "#005500"),X,Y,Ang,0,0,0,0,0,0,0]
    else:
        if MainS[9] == 0:
            Col1,Col2 = "#00DD00","#009900"
        elif MainS[9] == 1:
            Col1, Col2 = "#BBBB00", "#777700"
        elif MainS[9] == 2:
            Col1, Col2 = "#0000FF", "#000088"
        elif MainS[9] == 3:
            Col1, Col2= "#FF00FF", "#AA00AA"
        return [drawing.create_rectangle((X + 200) * Size, (Y + 200) * Size, (X + 201) * Size, (Y + 201) * Size, fill = Col1,outline = Col2), X + 200, Y + 100,False]

def Create2(X,Y,Ang = False):
    if Ang != False:
        return [drawing.create_rectangle(X * Size,Y * Size,(X + 1) * Size,(Y + 1) * Size,fill = "#0077DD",outline = "#0055DD"),X,Y,Ang,0,0,0]
    else:
        return [drawing.create_rectangle(X * Size, Y * Size, (X + 1) * Size, (Y + 1) * Size, fill="#00DDDD",outline="#0099DD"), X, Y,False,0,0,0]

def AppleCreate():
    global Snake
    global Apples,TotalApples
    while True:
        Cr = True
        X = random.randint(0,len(Table[0]) - 1)
        Y = random.randint(0, len(Table) - 1)
        for S in Snake:
            if S[1] == X and S[2] == Y:
                Cr = False
        if Cr:
            for A in Apples:
                if A[1] == X and A[2] == Y:
                    Cr = False
        if Cr:
            TotalApples += 1
            if random.random() > 0.98:
                Rand = random.randint(1,3)
                if Rand == 1:
                    Col1,Col2 = "#FFFF00","#AAAA00"
                elif Rand == 2:
                    Col1,Col2 = "#0000FF","#0000AA"
                elif Rand == 3:
                    Col1,Col2 = "#FF00FF","#AA00AA"
                Ap = [drawing.create_oval((X + 0.1) * Size,(Y + 0.1) * Size, (X + 0.9) * Size,(Y + 0.9) * Size, fill = Col1,outline = Col2),X,Y,TotalApples,Rand]
            else:
                Ap = [drawing.create_oval((X + 0.1) * Size, (Y + 0.1) * Size, (X + 0.9) * Size, (Y + 0.9) * Size,fill = "#FF0000", outline = "#AA0000"), X, Y,TotalApples,False]
            Apples.insert(len(Apples),Ap)
            return

def SnakeCreate(X,Y,Length):
    Tab = []
    for R in range(Length + 1):
        if R == 0:
            Tab.insert(R,Create2(X + R,Y,1e-10 + random.randint(0,4) * 90))
        else:
            Tab.insert(R,Create2(X + R, Y, False))
    return Tab

Table = []
Time = 0
Time2 = 0
Time3 = 0
TimeTotal = 0
Stop,Stop2,Stop3 = False,False,False
Printed = False
AngUS = 999
AngUS2 = 999
for Y in range(100):
    Table.insert(Y,[])
    for X in range(100):
        Table[Y].insert(X,random.randint(0,1))

Snake = []
for L in range(5):
    Snake.insert(L,Create(50 + L,50,90 * (L == 0)))
Snakes = []

for R in range(0):
    Snakes.insert(R, SnakeCreate(random.randint(0, 100),random.randint(0, 100), random.randint(3, 25)))

Apples = []
TotalApples = 0

for A in range(200):
    AppleCreate()

def update():
    global MainS
    global Stop, Stop2, Stop3
    global Time, Time2, Time3, TimeTotal
    global AngUS
    global AngUS2
    global Printed
    if Stop:
        if not Printed:
            Printed = True
            print('Время:' + str(TimeTotal) + "\nРазмер:" + str(len(Snake)))
    if not "space" in Hold:
        Stop3 = True
        if not Stop and not Stop2:
            MainS = Snake[0]
            for R in range(3):
                MainS[4 + R] -= 1 / 45.3463
            Time += 1 / 4
            if MainS[5] < 0:
                Time2 += 1 / 4
            else:
                Time2 += 1 / 12
            Time3 += 1 / 453.463
            TimeTotal += 1 / 45.3463
            if MainS[4] > 0 or MainS[5] > 0 or MainS[6] > 0:
                if MainS[10] == 0:
                    MainS[10] = 1
                    if MainS[9] == 1:
                        Col1,Col2,Col3,Col4 = "#BBBB00","#777700","#FFFF00","#AAAA00"
                    elif MainS[9] == 2:
                        Col1,Col2,Col3,Col4 = "#0000FF","#000088","#000066","#000044"
                    elif MainS[9] == 3:
                        Col1, Col2, Col3, Col4 = "#FF00FF","#AA00AA","#880088","#550055"
                    for S in Snake:
                        drawing.itemconfig(S[0], fill = Col1,outline = Col2)
                    drawing.itemconfig(MainS[0], fill = Col3,outline = Col4)
            else:
                if MainS[10] == 1:
                    MainS[9] = 0
                    MainS[10] = 0
                    for S in Snake:
                        drawing.itemconfig(S[0], fill = "#00DD00",outline = "#009900")
                    drawing.itemconfig(MainS[0], fill = "#007700",outline = "#005500")
            if Time3 >= 1:
                Time3 = 0
                Snakes.insert(len(Snakes), SnakeCreate(random.randint(0, 100), random.randint(0,100), random.randint(3, 25)))
                if random.random() < 30 / len(Apples):
                    AppleCreate()
            AngU = 999
            AngU2 = 999
            if "a" in Hold or "left" in Hold:
                AngU = 0
            elif "w" in Hold or "up" in Hold:
                AngU = 90
            elif "d" in Hold or "right" in Hold:
                AngU = 180
            elif "s" in Hold or "down" in Hold:
                AngU = 270
            if AngU != 999:
                if round(AngU) != (round(MainS[3]) + 180) % 360:
                    AngUS = AngU
            if Time >= 1:
                Time = 0
                if AngUS != 999:
                    MainS[3] = round(AngUS) + 1e-10
                S = copy.deepcopy(Snake[-1])
                del Snake[-1]
                Snake.insert(1,S)
                S[1],S[2] = MainS[1],MainS[2]
                drawing.coords(S[0], S[1] * Size, S[2] * Size, (S[1] + 1) * Size, (S[2] + 1) * Size)
                MainS[1] = round(MainS[1] - math.cos(math.radians(MainS[3])))
                MainS[2] = round(MainS[2] - math.sin(math.radians(MainS[3])))
                drawing.coords(MainS[0], MainS[1] * Size, MainS[2] * Size, (MainS[1] + 1) * Size, (MainS[2] + 1) * Size)
                Found = False
                for A in Apples:
                    if MainS[6] > 0:
                        if abs(MainS[1] - A[1]) <= 3 and abs(MainS[2] - A[2]) <= 3:
                            Found = True
                    else:
                        if MainS[1] == A[1] and MainS[2] == A[2]:
                            Found = True
                    if Found:
                        Found = False
                        if A[4]:
                            MainS[3 + A[4]] = max(MainS[3 + A[4]],0) + 10
                            MainS[9] = A[4]
                            MainS[10] = 0
                        Apples.remove(A)
                        AppleCreate()
                        drawing.delete(A[0])
                        L = len(Snake) - 1
                        Snake.insert(L + 2,Create(Snake[L][1],Snake[L][2]))
                if Time2 >= 1:
                    Time2 = 0
                    for S2 in Snakes:
                        MainS2 = S2[0]
                        if random.random() >= 0.99:
                            Keys = random.randint(1,4)
                            if Keys == 1:
                                MainS2[4] = 0
                            elif Keys == 2:
                                MainS2[4]= 90
                            elif Keys == 3:
                                MainS2[4] = 180
                            elif Keys == 4:
                                MainS2[4] = 270
                            if MainS2[4] != 999:
                                if round(MainS2[4]) != (round(MainS2[5]) + 180) % 360:
                                    MainS2[5] = MainS2[4]
                            if MainS2[5] != 999:
                                MainS2[3] = round(MainS2[5]) + 1e-10
                        if AngUS2 != 999:
                            MainS2[3] = round(AngUS2) + 1e-10
                        S = copy.deepcopy(S2[-1])
                        del S2[-1]
                        S2.insert(1, S)
                        S[1], S[2] = MainS2[1], MainS2[2]
                        drawing.coords(S[0], S[1] * Size, S[2] * Size, (S[1] + 1) * Size, (S[2] + 1) * Size)
                        MainS2[1] = round(MainS2[1] - math.cos(math.radians(MainS2[3])))
                        MainS2[2] = round(MainS2[2] - math.sin(math.radians(MainS2[3])))
                        if MainS2[1] < 0:
                            MainS2[1] = len(Table) - 1
                        if MainS2[1] >= len(Table):
                            MainS2[1] = 0
                        if MainS2[2] < 0:
                            MainS2[2] = len(Table) - 1
                        if MainS2[2] >= len(Table):
                            MainS2[2] = 0
                        drawing.coords(MainS2[0], MainS2[1] * Size, MainS2[2] * Size, (MainS2[1] + 1) * Size,(MainS2[2] + 1) * Size)
                if MainS[1] < 0 or MainS[1] >= len(Table[0]) or MainS[2] < 0 or MainS[2] >= len(Table):
                    drawing.create_rectangle(Snake[1][1] * Size, Snake[1][2]  * Size, (Snake[1][1]  + 1) * Size, (Snake[1][2] + 1) * Size,fill="#AA0000", outline="#880000")
                    Stop = True

                if not Stop:
                    for S in Snake:
                        if S[3] == False and MainS[1] == S[1] and MainS[2] == S[2]:
                            drawing.create_rectangle(S[1] * Size, S[2] * Size, (S[1] + 1) * Size, (S[2] + 1) * Size, fill="#AA0000",outline="#880000")
                            Stop = True
                            break
                    for S2 in Snakes:
                        S2[0][6] += 1 / 45
                        if S2[0][6] >= 1:
                            for S in S2:
                                if MainS[1] == S[1] and MainS[2] == S[2]:
                                    if MainS[4] <= 0:
                                        drawing.create_rectangle(S[1] * Size, S[2] * Size, (S[1] + 1) * Size, (S[2] + 1) * Size, fill="#AA0000",outline="#880000")
                                        Stop = True
                                        break
                                    else:
                                        for S3 in S2:
                                            drawing.delete(S3[0])
                                        Snakes.remove(S2)


    else:
        if Stop3:
            Stop2 = not Stop2
        Stop3 = False
    Main.after(16,update)

def draw():
    drawing.delete("all")

Hold = set()
def Down(Key):
    Hold.add(Key.keysym.lower())

def Up(Key):
    Hold.discard(Key.keysym.lower())

Main.bind("<KeyPress>", Down)
Main.bind("<KeyRelease>", Up)

update()
Main.mainloop()
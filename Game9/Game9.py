import copy
import tkinter as t
import math
import random
from tkinter import *
from tkinter import ttk
import sys
from PIL import Image

TankColors = [["#444444","#AAAAAA"],["#880000","#AAAA00"],]
def CreateTank(Team,X,Y):
    global Size,Tanks,TankColors
    Col = TankColors[Team]
    T = drawing.create_rectangle((X + 0.15) * Size,(Y + 0.15) * Size,(X + 0.85) * Size,(Y + 0.85) * Size,fill = Col[0],outline = Col[1])
    try:
        A = Tanks[Team]
    except:
        Tanks.insert(Team,[])
    Tanks[Team].insert(len(Tanks[Team]),[T,X,Y,0.0,5,0,0,0,""])

Solid = ["1","2"]
Tanks = [[]]
Bullets = []
Main = t.Tk()
Size = 40
TimeCreate = 2
drawing = t.Canvas(Main,width = 798,height = 798)
drawing.create_rectangle(-1900,-1900,1900,1900,fill = "#101010")
drawing.pack()
CreateTank(0,2,2)
CreateTank(0,3,3)
Main.configure(bg = "#333333")
Main.geometry("1900x1000")

def CheckCollision(X,Y,W,H,Type = "T"):
    global Solid
    Block = False
    Pos = []
    XR,YR = round(X + W / 2 - 0.01),round(Y + H / 2 - 0.01)
    XR2, YR2 = round(X - W / 2 + 0.02), round(Y - H / 2 + 0.02)
    try:
        if World[YR][XR][0] in Solid:
            Block = World[YR][XR][0]
            Pos = [YR,XR]
        elif World[YR2][XR2][0] in Solid:
            Block = World[YR2][XR2][0]
            Pos = [YR2, XR2]
        elif World[YR][XR2][0] in Solid:
            Block = World[YR][XR2][0]
            Pos = [YR, XR2]
        elif World[YR2][XR][0] in Solid:
            Block = World[YR2][XR][0]
            Pos = [YR2, XR]
        if Block:
            if Type == "B" and Block == "2":
                drawing.delete(World[Pos[0]][Pos[1]][1])
                del World[Pos[0]][Pos[1]][0]
            return False
        return True
    except:
        return False


def Shoot(Tank,X,Y,Rot):
    global Bullets
    Bullet = [drawing.create_rectangle((X + 0.35) * Size,(Y + 0.35) * Size,(X + 0.65) * Size,(Y + 0.65) * Size,fill = "#AA5500",outline = ""),X,Y,math.radians(Rot),Tank]
    Bullets.insert(len(Bullets),Bullet)

def Update():
    global TimeCreate
    TimeCreate += 1 / 50
    if TimeCreate >= 1:
        TimeCreate -= 1
        CreateTank(1,random.randint(1,18), random.randint(16,18))
    try:
        if Tanks[0][0][4] > 0:
            TankM = Tanks[0][0]
            TankM[7] += 0.1
            if "d" in Hold:
                if CheckCollision(TankM[1] + 0.05,TankM[2],0.9,0.9):
                    TankM[1] += 0.05
                TankM[3] = 0.0
            elif "a" in Hold:
                if CheckCollision(TankM[1] - 0.05, TankM[2],0.9,0.9):
                    TankM[1] -= 0.05
                TankM[3] = 180
            elif "w" in Hold:
                if CheckCollision(TankM[1], TankM[2] - 0.05, 0.9, 0.9):
                    TankM[2] -= 0.05
                TankM[3] = 270
            elif "s" in Hold:
                if CheckCollision(TankM[1], TankM[2] + 0.05,0.9,0.9):
                    TankM[2] += 0.05
                TankM[3] = 90

            if "space" in Hold:
                if TankM[7] >= 1:
                    TankM[7] = 0.0001
                    Shoot(TankM[0],TankM[1],TankM[2],TankM[3])
            drawing.coords(TankM[0], (TankM[1] + 0.05) * Size, (TankM[2] + 0.05) * Size, (TankM[1] + 0.95) * Size, (TankM[2] + 0.95) * Size)
        else:
            drawing.delete(Tanks[0][0][0])
            del Tanks[0][0]
    except:
        A = 1
    try:
        if Tanks[0][1][4] > 0:
            TankM = Tanks[0][1]
            TankM[7] += 0.1
            if "right" in Hold:
                if CheckCollision(TankM[1] + 0.05, TankM[2], 0.9, 0.9):
                    TankM[1] += 0.05
                TankM[3] = 0.0
            elif "left" in Hold:
                if CheckCollision(TankM[1] - 0.05, TankM[2], 0.9, 0.9):
                    TankM[1] -= 0.05
                TankM[3] = 180
            elif "up" in Hold:
                if CheckCollision(TankM[1], TankM[2] - 0.05, 0.9, 0.9):
                    TankM[2] -= 0.05
                TankM[3] = 270
            elif "down" in Hold:
                if CheckCollision(TankM[1], TankM[2] + 0.05, 0.9, 0.9):
                    TankM[2] += 0.05
                TankM[3] = 90
            if "clear" in Hold or "return" in Hold:
                if TankM[7] >= 1:
                    TankM[7] = 0.001
                    Shoot(TankM[0], TankM[1], TankM[2], TankM[3])
            drawing.coords(TankM[0], (TankM[1] + 0.05) * Size, (TankM[2] + 0.05) * Size, (TankM[1] + 0.95) * Size,(TankM[2] + 0.95) * Size)
        else:
            drawing.delete(Tanks[0][1][0])
            del Tanks[0][1]
    except:
        A = 1

    for R in range(1,len(Tanks)):
        Team = Tanks[R]
        for Tm in range(len(Team)):
            try:
                T = Team[Tm]
                if T[4] > 0:
                    T[5] += random.random() ** 50 * 2
                    T[6] += 0.05
                    if T[5] >= 1:
                        T[5] -= 1
                        T[8] = random.choice(["","w","a","s","d"])
                    if T[6] >= 1:
                        T[6] = 0.0001
                        Shoot(T[0], T[1], T[2], T[3])
                    if T[8] == "d":
                        if CheckCollision(T[1] + 0.05, T[2], 0.9, 0.9):
                            T[1] += 0.05
                            T[3] = 0.0
                    elif T[8] == "a":
                        if CheckCollision(T[1] - 0.05, T[2], 0.9, 0.9):
                            T[1] -= 0.05
                            T[3] = 180
                    elif T[8] == "w":
                        if CheckCollision(T[1], T[2] - 0.05, 0.9, 0.9):
                            T[2] -= 0.05
                            T[3] = 270
                    elif T[8] == "s":
                        if CheckCollision(T[1], T[2] + 0.05, 0.9, 0.9):
                            T[2] += 0.05
                            T[3] = 90
                    drawing.coords(T[0], (T[1] + 0.05) * Size, (T[2] + 0.05) * Size, (T[1] + 0.95) * Size,(T[2] + 0.95) * Size)
                else:
                    drawing.delete(T[0])
                    del Team[Tm]
            except:
                A = 1
    Bul = 0
    for Buls in range(len(Bullets)):
        B = Bullets[Bul]
        for Team in Tanks:
            try:
                for T in Team:
                    if B[4] != "idk" and T[0] != B[4]:
                        if abs(T[1] - B[1]) < 0.565 and abs(T[2] - B[2]) < 0.565:
                            T[4] -= 1
                            B[4] = "idk"
                            drawing.delete(B[0])
                            del B
                            break
            except:
                break
        try:
            if not CheckCollision(B[1],B[2],0.2,0.2,"B"):
                B[4] = "idk"
                drawing.delete(B[0])
                Bullets.remove(B)
                Bul -= 1
            B[1] += math.cos(B[3]) * 0.25
            B[2] += math.sin(B[3]) * 0.25
            drawing.coords(B[0], (B[1] + 0.35) * Size, (B[2] + 0.35) * Size, (B[1] + 0.65) * Size, (B[2] + 0.65) * Size)
        except:
            A = 1
        Bul += 1

    Main.after(16,Update)

Colors = {"1":"#551100","2":"#331100"}
World = []
XP,YP = 0,0
with open("Level", "r") as file:
    for Row in file:
        XP = 0
        World.insert(YP,[])
        for Sym in Row:
            if Sym in Colors:
                Obj = drawing.create_rectangle(XP * Size,YP * Size,(XP + 1) * Size,(YP + 1) * Size,fill = Colors[Sym],outline = "")
            else:
                Obj = 0
            World[YP].insert(XP, [Sym,Obj])
            XP += 1
        YP += 1

Hold = set()
def Down(Key):
    Hold.add(Key.keysym.lower())

def Up(Key):
    Hold.discard(Key.keysym.lower())

Main.bind("<KeyPress>", Down)
Main.bind("<KeyRelease>", Up)

Update()
Main.mainloop()
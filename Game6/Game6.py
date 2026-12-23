import tkinter as t
import math
from tkinter import *
from tkinter import ttk
import random

Main = t.Tk()
W,H = 1000,750
drawing = t.Canvas(Main,width = W,height = H)
drawing.pack()
Main.geometry(str(W) + "x" + str(H) + "+250+50")
Main.resizable(False,False)
XP,YP = 0,0
Colors = {"0":"#0088DD","1":"#613927","2":"#DDCC00","3":"#33DD00","4":"#502719","5":"#DD6600","6":"#775037","P1":"#BB0000","P2":"#00BB00"}
Solid = ["1","2","4","6"]
World = []
IDs = []
Players = []
Size = 30
XC,YC = 0,0
drawing.create_rectangle(-1900, -1900, 1900, 1900, fill="#0088DD")
with open("Level 1-1", "r") as file:
    for Row in file:
        XP = 0
        World.insert(YP,[])
        IDs.insert(YP, [])
        for Block in Row:
            World[YP].insert(XP, Block)
            IDs[YP].insert(XP, 0)
            if Block != "0" and Block != "\n":
                if Block == "P":
                    Players.insert(len(Players),[XP,YP,0,0,XP,YP,0,0,0,0,drawing.create_rectangle(XP * Size,YP * Size,(XP + 1) * Size,(YP + 1) * Size,fill = Colors[Block + str(len(Players) + 1)],outline = ""),0,0.001])
                else:
                    IDs[YP][XP] = drawing.create_rectangle(XP * Size, YP * Size, (XP + 1) * Size, (YP + 1) * Size,fill = Colors[Block],outline="")
            XP += 1
        YP += 1

def update():
    global XC,YC
    Pl = 0
    if Players[0][2] != 0:
        Players[0][12] = Players[0][2]
    XC = min(XC + (min(Players[0][0] + 3,15.5) - Players[0][0] - XC - (abs(Players[0][12]) / Players[0][12]) * 3) * 0.1,0)
    for P in Players:
        PX,PY = P[0],P[1]
        PVX,PVY = P[2],P[3]
        Colliding = False
        W = World[round(PY - 0.51 * abs(PVY + 0.01) / (PVY + 0.01))]
        if W[max(round(PX - 0.45),0)] in Solid or W[max(round(PX + 0.45),0)] in Solid:
            Colliding = True
            PY = round(PY + 0.1)
            PVY = 0

        if Pl == 0:
            if "w" in Hold or "space" in Hold:
                if Players[0][6] > 0:
                    Players[0][6] -= 0.037
                    PVY = 11
                if Colliding:
                    if Players[0][7] == 1:
                        Players[0][7] = 0
                        Players[0][6] = 1
            else:
                if Colliding:
                    Players[0][6] = 1
                else:
                    Players[0][6] = 0
                    Players[0][7] = 1

        if Pl == 1:
            if "p" in Hold or "up" in Hold or "clear" in Hold:
                if Players[1][6] > 0:
                    Players[1][6] -= 0.037
                    PVY = 11
                if Colliding:
                    if Players[1][7] == 1:
                        Players[1][7] = 0
                        Players[1][6] = 1
            else:
                if Colliding:
                    Players[1][6] = 1
                else:
                    Players[1][6] = 0
                    Players[1][7] = 1

        PVX *= 0.9
        Colliding = False
        W = World[math.floor(PY)]
        XU = max(round(PX + 0.5 * abs(PVX) / (0.01 + PVX) + PVX * 1 / 60), -1)
        Col = W[XU]
        if Col in Solid:
            Colliding = True
            PX = round(PX)
            PVX = 0
        else:
            if Col == "3" or (Col == "1" and P[8] == 1) or Col == "5":
                Collide(P,Col,XU,math.floor(PY))
        if not Colliding:
            PX += PVX * (1 / 60)
        PY -= PVY * (1 / 60)

        Colliding = False
        YU = round(PY - 0.51 * abs(PVY + 0.01) / (PVY + 0.01))
        W = World[YU]
        Col1 = W[max(round(PX - 0.45), 0)]
        Col2 = W[max(round(PX + 0.45), 0)]
        if Col1 in Solid or Col2 in Solid:
            PY = round(PY + 0.1)
            if Col1 in Solid:
                BlockCol = int(Col1)
                XU = max(round(PX - 0.45), 0)
                if PVY > 0:
                    Collide(P,BlockCol, XU, YU)
            if Col2 in Solid:
                BlockCol = int(Col2)
                XU = max(round(PX + 0.45), 0)
                if PVY > 0:
                    Collide(P,BlockCol,XU,YU)

            Colliding = True

            PVY = 0
            P[6] = 0

        PVY = max(PVY - 1,-23)
        if P[1] != 1:
            P[0], P[1] = PX, PY
            P[2], P[3] = PVX, PVY
        else:
            P[1] = 1.1
            P[2], P[3] = 0,0
        Pl += 1

    if "d" in Hold:
        Players[0][2] += 1
    if "a" in Hold:
        Players[0][2] -= 1
    if "apostrophe" in Hold or "right" in Hold:
        Players[1][2] += 1
    if "l" in Hold or "left" in Hold:
        Players[1][2] -= 1
    Pl = 0
    for P in Players:
        Pl += 1
        drawing.delete(P[10])
        P[10] = drawing.create_rectangle((P[0] + XC) * Size, (P[1] + YC) * Size, (P[0] + XC + 1) * Size, (P[1] + YC + 1) * Size, fill=Colors["P" + str(Pl)], outline="")

    draw()
    Main.after(8,update)

def Collide(P,Col,X,Y):
    Col = int(Col)
    if Col == 6 and P[8] == 1:
        Redraw(X,Y, "0")
    if Col == 2:
        Redraw(X,Y, "4")
        Redraw(X,Y - 1, "3")
    if Col == 3:
        Redraw(X, Y, "0")
        P[8] = 1
    if Col == 5:
        PlNum = 0
        for Pl in Players:
            PlNum += 1
            Pl[0] = PlNum
            Pl[1] = 1
            Pl[2] = 0
            Pl[3] = 0
        Players[0][12] = 0.001

def draw():
    global XC,YC
    YP = 0
    for W in World:
        XP = 0
        for X in W:
            if XP > 44 - XC:
                break
            elif XP > -2 - XC:
                XN,YN = XP + XC,YP + YC
                drawing.coords(IDs[YP][XP],XN * Size,YN * Size,(XN + 1) * Size,(YN + 1) * Size)
            XP += 1
        YP += 1

def Redraw(X,Y,Col):
    global IDs, Colors,Size
    if World[Y][X] == "0":
        IDs[Y][X] = drawing.create_rectangle(X * Size, Y * Size, (X + 1) * Size, (Y + 1) * Size,fill=Colors[Col], outline="")
    if Col != 0:
        World[Y][X] = Col
        drawing.itemconfig(IDs[Y][X],fill = Colors[Col])
    else:
        drawing.delete(IDs[Y][X])
Hold = set()
def Down(Key):
    Hold.add(Key.keysym.lower())

def Up(Key):
    Hold.discard(Key.keysym.lower())

Main.bind("<KeyPress>", Down)
Main.bind("<KeyRelease>", Up)

update()
Main.mainloop()
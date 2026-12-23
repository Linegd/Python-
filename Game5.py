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

Bounce = 1
Gravity = 0.25

XPress,YPress = 0,0
Balls = []
Created = False

drawing.create_rectangle(-W,-H,W,H,fill = "#777777")

def update():
    global Created
    if "space" in Hold or "return" in Hold:
        if "space" in Hold or Created:
            Create(XPress,YPress)
            Created = False
    else:
        Created = True

    for Ball in Balls:
        X,Y = Ball["X"],Ball["Y"]
        VX,VY = Ball["VX"],Ball["VY"]
        Rad = Ball["Rad"]
        X += VX
        Y += VY
        VY += Gravity
        if X - Rad < 0:
            X = Rad
            VX *= -Bounce
        elif X + Rad > W:
            X = W - Rad
            VX *= -Bounce

        if Y - Rad < 0:
            Y = Rad + 4
            VY *= -Bounce
        elif Y + Rad >= H:
            Y = H - Rad
            VY *= -Bounce

        for Check in Balls:
            if Check["ID"] != Ball["ID"]:
                X2, Y2 = Check["X"], Check["Y"]
                Rad2 = Check["Rad"]
                D = (X2 - X) ** 2 + (Y2 - Y) ** 2
                if D < (Rad2 + Rad) ** 2:
                    VX2, VY2 = Check["VX"], Check["VY"]
                    D2 = math.sqrt(D) + 0.00001
                    Nx = (X2 - X) / D2
                    Ny = (Y2 - Y) / D2
                    UVx = VX2 - VX
                    UVy = VY2 - VY
                    Vn = UVx * Nx + UVy * Ny
                    VX += Vn * Nx
                    VY += Vn * Ny
                    VX2 -= Vn * Nx
                    VY2 -= Vn * Ny
                    Overlap = ((Rad + Rad2) - D2) / 2
                    X -= Overlap * Nx
                    Y -= Overlap * Ny
                    X2 += Overlap * Nx
                    Y2 += Overlap * Ny
                    Check["X"], Check["Y"] = X2, Y2
                    Check["VX"], Check["VY"] = VX2, VY2
        drawing.coords(
            Ball["ID"],
            X - Rad, Y - Rad, X + Rad, Y + Rad
        )
        Ball["X"], Ball["Y"] = X,Y
        Ball["VX"], Ball["VY"] = VX,VY
    Main.after(10,update)

def Ang(x1,y1,x2,y2):
    return math.atan2(y2 - y1,x2 - x1)

def Create(X,Y):
    global Balls
    Color = "#"
    for R in range(3):
        Color = Color + "{:02X}".format(random.randint(0, 255))
    Rad = random.randint(20,50)
    ID = drawing.create_oval(X - Rad, Y - Rad, X + Rad, Y + Rad, fill = Color)
    Balls.insert(len(Balls),{"ID":ID,"X":X,"Y":Y,"VX":0,"VY":0,"Rad":Rad})


def Mouse(event):
    global XPress,YPress
    XPress,YPress = event.x, event.y

Main.bind("<Motion>", Mouse)
Hold = set()

def Down(Key):
    Hold.add(Key.keysym.lower())

def Up(Key):
    Hold.discard(Key.keysym.lower())

Main.bind("<KeyPress>", Down)
Main.bind("<KeyRelease>", Up)

update()
Main.mainloop()
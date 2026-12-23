import copy
import tkinter as t
import math
from tkinter import *
from tkinter import ttk
import sys
import random
from PIL import Image
import colorsys

sys.setrecursionlimit(999999)
Main = t.Tk()
W,H = 800,800
Size = 0.75
W2,H2 = int(W * Size),int(H * Size)
W3,H3 = Main.winfo_vrootwidth(),Main.winfo_vrootheight()
drawing = t.Canvas(Main,width = W,height = H)
drawing.pack()
Main.configure(bg = "#000000")
Main.geometry(str(W) + "x" + str(H) + "+" + str(int((W3 - W) / 2)) + "+" + str(int((H3 - H) / + 8)))
Main.resizable(False,False)
YSize = round(H)
XSize = round(W)
drawing.create_rectangle(-1900,-1900,1900,1900,fill = "#090909")

Char = [int(W2 / 2),int(H2 / 2),0.0]
World = []
Draws = []
for Y in range(W2 + 1):
    World.insert(Y, [])
    Draws.insert(Y, [])
    for X in range(H2 + 1):
        World[Y].insert(X,0)
        Draws[Y].insert(X,False)

Rules = [
    ["+",">"], #-2
    ["+", "^"],  # -1
    ["+", "<"],  # 0
    ["+", "^"],  # 1
    ["+", "^"],  # 2
]
Rules = [
    ["+","<"], #-2
    ["+", "<"],  # -1
    ["+", ">"],  # 0
    ["+", "^"],  # 1
    ["+", "<"],  # 2
]

def Update():
    global Char
    for R in range(100):
        X,Y,Ang = Char
        X2,Y2 = round(X + math.cos(Ang)),round(Y + math.sin(Ang))
        Ang2 = Ang
        B = max(min(2 + World[Y][X] - World[Y2][X2],3),0)
        Block,Move = Rules[B]
        if Block == "-":
            World[Y][X] -= 1
        else:
            World[Y][X] += 1
        if Move == "<":
            Ang2 -= math.radians(90)
        elif Move == ">":
            Ang2 += math.radians(90)
        X2, Y2 = round(X + math.cos(Ang2)), round(Y + math.sin(Ang2))
        draw(X,Y,World[Y][X])
        Char = X2,Y2,Ang2
    Main.after(1,Update)

def draw(X,Y,H):
    Col = RGB((H - 1) * 20)
    if not Draws[Y][X]:
        Draws[Y][X] = drawing.create_rectangle(X / Size,Y / Size,(X + 1) / Size,(Y + 1) / Size,outline = "")
    drawing.itemconfig(Draws[Y][X],fill = Col)

def RGB(D):
    R,G,B = colorsys.hsv_to_rgb((D % 360) / 360, 1, 1)
    R,G,B = round(R * 255),round(G * 255),round(B * 255)
    return f"#{R:02X}{G:02X}{B:02X}"

Update()
Main.mainloop()
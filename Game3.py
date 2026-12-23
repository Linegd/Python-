import copy
import tkinter as t
import math
from tkinter import *
from tkinter import ttk
import sys
import random
from PIL import Image

sys.setrecursionlimit(999999)
Main = t.Tk()
W,H = 798,798
W2,H2 = Main.winfo_vrootwidth(),Main.winfo_vrootheight()
drawing = t.Canvas(Main,width = W,height = H)
drawing.pack()
Main.configure(bg = "#000000")
Main.geometry(str(W) + "x" + str(H) + "+" + str(int((W2 - W) / 2)) + "+" + str(int((H2 - H) / + 8)))
Main.resizable(False,False)
YSize = round(H)
XSize = round(W)
Table = []
Enemies = []
Particles = []
Weapons = []
XPress = W / 2 + 50
YPress = H / 2
Color = "#000000"
BrushSize = 5
drawing.create_rectangle(-1900,-1900,1900,1900,fill = "#555555")
CurrentShape = []
Tapped = False
Holding = False
HoldShow = drawing.create_line(1000,1000,1001,1001,width = 3)
PointShow = drawing.create_oval(1000,1000,1020,1020,fill = "#660000",outline = "#444444")
Base = drawing.create_oval(W / 2 - 20,H / 2 - 20,W / 2 + 20,H / 2 + 20,fill = "#55AA00",outline = "#AAAAAA")
BaseHP = 100

EnemyStats = [
    {"HP":100.5,"Speed":3,"Size":20,"Color":"#AA0000"},
    {"HP": 1.0, "Speed": 4, "Size": 30, "Color": "#BB5A00"},
    {"HP": 2.5, "Speed": 2, "Size": 25, "Color": "#CCCC00"},
    {"HP": 3, "Speed": 15, "Size": 15, "Color": "#00CC00"},
    {"HP": 50, "Speed": 0.75, "Size": 45, "Color": "#00AAFF"},
    {"HP": 5, "Speed": 5, "Size": 5, "Color": "#0055FF"},
    {"HP": 10, "Speed": 3, "Size": 20, "Color": "#AA0000"},
    {"HP": 10, "Speed": 3, "Size": 20, "Color": "#AA0000"},

]

WeaponStats = [
    {"DMG":10,"Speed":10,"Size":12,"Follow":0,"Amount":8,"Spread":360,"Color":"#AA0055"},
]

def EnemyCreate(Type,X = 900,Y = 0):
    global EnemyStats
    S = EnemyStats[Type]
    HP,Speed,Size,Color = S["HP"],S["Speed"] / 3,S["Size"],S["Color"]
    Enemies.insert(
        -1,
        {
            "ID":drawing.create_oval(X - Size / 2,Y - Size / 2,X + Size / 2,Y + Size / 2,fill = Color),
            "Type":Type,"X":X,"Y":Y,"Size":Size,"HP":HP,"MaxHP":HP,"Speed":Speed,"Color":Color
        }
    )
EnemyCreate(0,0,500)
def ParticleCreate(Type,X,Y,Amount):
    global Particles
    Col = EnemyStats[Type]["Color"]
    SizeUse = EnemyStats[Type]["Size"]
    for R in range(Amount):
        Size = SizeUse * (4.5 + random.random()) / 20
        Ang = random.random() * math.pi * 2
        Speed = random.random() * 22
        XVel,YVel = math.cos(Ang) * Speed,math.sin(Ang) * Speed
        Particles.insert(-1,{
            "ID":drawing.create_oval(X - Size / 2,Y - Size / 2,X + Size / 2,Y + Size / 2,fill = Col,outline = "#000000"),
            "X":X,"Y":Y,"XVel":XVel,"YVel":YVel,"Size":Size
        })

def DMGEnemy(E,DMG):
    global Enemies
    E["HP"] -= DMG
    ParticleCreate(E["Type"],E["X"],E["Y"],min(int((2 + DMG) ** 0.275 * 5 / (1 + E["MaxHP"]) ** 0.375),50))
    if E["HP"] <= 0:
        drawing.delete(E["ID"])
        Enemies.remove(E)

def WeaponCreate(Type,Level):
    global WeaponStats
    Wp = WeaponStats[Type]
    DMG,Speed,Size,Amount,Spread,Follow,Col = Wp.get("DMG") or 1,Wp.get("Speed") or 5,Wp.get("Size") or 10,Wp.get("Amount") or 1,Wp.get("Spread") or 180,Wp.get("Follow") or 0,Wp.get("Color") or "#000000"
    Enemy = Closest({"X":W / 2,"Y":H / 2},Enemies)
    if Enemy:
        if not Follow:
            AngU = math.atan2(H / 2 - Enemy["Y"],W / 2 - Enemy["X"]) - math.radians(Spread / 2)
        else:
            AngU = 0.0
        for R in range(Amount):
            if Amount > 1:
                Ang = AngU + math.radians(Spread / (Amount - math.sin(math.radians(Spread / 2))) * R)
            else:
                Ang = AngU + math.radians(Spread / 2)
            Weapons.insert(-1, {
                "ID": drawing.create_oval(W,H,W,H,fill = Col,outline="#000000"),
                "X": W / 2, "Y": H / 2,"Ang":Ang,"DMG":DMG,"Speed":Speed,"Size":Size,"Amount":Amount,"Follow":Follow,"Level":Level,"Time":0
            })

def Closest(Act,Tab):
    try:
        X,Y = Act["X"],Act["Y"]
        Dist = 1e9
        Close = None
        for T in Tab:
            D = (X - T["X"]) ** 2 + (Y - T["Y"]) ** 2
            if D <= Dist:
                Dist = D
                Close = T
        return Close
    except:
        return None

EnemyTime = 0
Wave = 0
Upgrades = [
    [1,10,0,0.5,0.3],
    [0,50,0,0.4,0],
    [0,500,0,0.1,0]
]

for R in range(1,1):
    Ang = random.random() * math.pi * 2
    Dist = (1 + random.random()) * 300
    EnemyCreate(int(random.randint(1,3025) ** 0.245),W / 2 + math.cos(Ang) * Dist,H / 2 + math.sin(Ang) * Dist)

def update():
    global Tapped,HoldShow,PointShow,W,H,BaseHP,EnemyTime,Wave
    Wave += 1 / 900
    EnemyTime += random.random() ** 100 * (Wave + 1) ** 0.5
    if EnemyTime >= 1:
        EnemyTime -= 1
        Type = random.randint(0,math.floor(Wave ** 0.5))
        if random.random() > 0.5:
            X = 825 - random.randint(0,1) * 850
            Y = (random.random() - 0.5) * 1650
        else:
            X = (random.random() - 0.5) * 1650
            Y = 825 - random.randint(0, 1) * 850
        EnemyCreate(Type,X,Y)
    Enemy = Closest({"X":W / 2,"Y":H / 2},Enemies)
    for Upg in range(len(Upgrades)):
        U = Upgrades[Upg]
        U[2] = min(U[2],1) + U[0] ** (U[4] + 1e-6) * U[3] / 30
        if U[2] >= 1 and Enemy:
            U[2] -= 1
            WeaponCreate(Upg,U[0])
    for WP in Weapons:
        X, Y, Size,Speed = WP["X"], WP["Y"], WP["Size"] / 2,WP["Speed"]
        WP["Time"] += 0.02
        Enemy = Closest(WP, Enemies)
        Follow = WP.get("Follow")
        if Follow:
            if not WP.get("Close") or WP["Close"]["HP"] <= 0:
                WP["Close"] = Closest(WP, Enemies)
            Close = WP["Close"]
            if Close:
                X2,Y2 = Close["X"],Close["Y"]
                Ang = math.atan2(Y - Y2,X - X2)
                if (abs(Ang - WP["Ang"]) % (math.pi * 2)) > 0.001:
                    Dist = (X - X2) ** 2 + (Y - Y2) ** 2
                    Add = min(WP["Time"],1) * min(1 + 10000 / Dist,math.pi) * Speed * Follow * ((Ang - WP["Ang"]) % (math.pi * 2)) ** 0.725 / 200
                    WP["Ang"] = (math.pi + WP["Ang"] + Add)  % (math.pi * 2) - math.pi
        Ang = WP["Ang"]
        X -= math.cos(Ang) * Speed
        Y -= math.sin(Ang) * Speed
        if X > -20 and X < W + 20 and Y > -20 and Y < H + 20:
            if Enemy:
                X2,Y2,Size2 = Enemy["X"],Enemy["Y"],Enemy["Size"]
                if (X - X2) ** 2 + (Y - Y2) ** 2 <= (Size * 2 + Size2) ** 2 / 4:
                    DMGEnemy(Enemy,WP["DMG"] * WP["Level"])
                    drawing.delete(WP["ID"])
                    Weapons.remove(WP)

            WP["X"], WP["Y"] = X, Y
            drawing.coords(WP["ID"], X - Size, Y - Size, X + Size, Y + Size)
        else:
            drawing.delete(WP["ID"])
            Weapons.remove(WP)

    if Holding:
        if not Tapped:
            Tapped = True
            for E in Enemies:
                try:
                    X, Y, Size = E["X"], E["Y"], E["Size"] / 2
                    if (X - XPress) ** 2 + (Y - YPress) ** 2 <= (Size + 1) ** 2:
                        DMGEnemy(E,4)
                except:
                    A = 1
    else:
        Tapped = False
    drawing.coords(HoldShow,W / 2,H / 2,XPress,YPress)
    drawing.coords(PointShow,XPress - 6,YPress - 6,XPress + 6,YPress + 6)
    for E in Enemies:
        X,Y,Size = E["X"],E["Y"],E["Size"] / 2
        Ang = math.atan2(Y - H / 2,X - W / 2)
        X -= math.cos(Ang) * E["Speed"]
        Y -= math.sin(Ang) * E["Speed"]
        if (X - W / 2) ** 2 + (Y - H / 2) ** 2 <= (35 - Size) ** 2:
            BaseHP -= 0.1
            X,Y = W / 2 + math.cos(Ang) * (35 - Size),H / 2 + math.sin(Ang) * (35 - Size)
        drawing.coords(E["ID"],X - Size,Y - Size,X + Size,Y + Size)
        E["X"],E["Y"] = X,Y
    for P in Particles:
        X,Y,XVel,YVel,Size = P["X"],P["Y"],P["XVel"],P["YVel"],P["Size"] / 2
        YVel += 1
        Y += YVel / 4
        if Y <= W + 10:
            X += XVel / 5
            drawing.coords(P["ID"], X - Size, Y - Size, X + Size, Y + Size)
            P["X"], P["Y"], P["XVel"], P["YVel"], P["Size"] = X,Y,XVel,YVel,Size * 2
        else:
            drawing.delete(P["ID"])
            Particles.remove(P)

    Main.after(16,update)

def Move(E):
    global XPress,YPress
    XPress,YPress = E.x, E.y

def Hold(E):
    global Holding
    Holding = True

def Unhold(E):
    global Holding
    Holding = False

Main.bind("<Motion>", Move)
drawing.bind("<Button-1>",Hold)
drawing.bind("<ButtonRelease->",Unhold)

update()
Main.mainloop()
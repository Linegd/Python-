Labyrinth = [
    "########################",
    "#P#0##0000000000#000000#",
    "#0#0000000000000#####00#",
    "#0#000000000000000#000##",
    "#0##000000000000#0#0000#",
    "#00000000000000##0###00#",
    "################00#0000#",
    "#0#000000#0000000##0#0##",
    "#0##00000000000###00000#",
    "#00000#0#0000000###0##0#",
    "#0#00000#0#000000##0####",
    "#0#################0000#",
    "#00000000000000000000#0#",
    "########################",
]
for Y in range(1):
    try:
        a = Labyrinth[Y]
    except:
        Labyrinth.insert(Y,"")
    for X in range(1):
        Labyrinth[Y] = Labyrinth[Y] + "?"
Found = False
X,Y = 0,0
for y in Labyrinth:
    if y.find("P") != -1:
        X = y.find("P")
        Found = True
        break
    if Found:
        break
    Y += 1
import tkinter as t
import time
import random
window = t.Tk()
window.title("ИГРАААААААААААААААААААААААААААААААААААААААААААААААААААААААААААААААААААААААААААААААААААААААААААА")
canvas = t.Canvas(window,width = 1700,height = 1000)
window.geometry("1000x700")

def key_pressed(Key):
    try:
        K = Key.keysym.lower()
    except:
        K = Key.lower()
    global X,Y,Labyrinth
    XP,YP = X,Y
    XS,YS = X,Y
    XL,YL = X, Y
    while True:
        if K == "w" or K == "up":
            YP -= 1
        elif K == "a" or K == "left":
            XP -= 1
        elif K == "s" or K == "down":
            YP += 1
        elif K == "d" or K == "right":
            XP += 1
        else:
            break
        if YP < 0 or YP >= len(Labyrinth):
            YP = YL
            break
        if XP < 0 or XP >= len(Labyrinth[YP]):
            XP = XL
            break
        if Labyrinth[YP][XP] == "#":
            XP,YP = XL,YL
            break
        Labyrinth[YL] = Labyrinth[YL][:XL] + "1" + Labyrinth[YL][XL + 1:]
        XL,YL = XP,YP

    X,Y = XP,YP
    Labyrinth[YS] = Labyrinth[YS][:XS] + "1" + Labyrinth[YS][XS + 1:]
    Labyrinth[Y] = Labyrinth[Y][:X] + "P" + Labyrinth[Y][X + 1:]
    draw()

canvas.pack()
size = 30
def draw():
    global Labyrinth
    canvas.delete("all")
    canvas.create_rectangle(-1750,-1500,1750,1500, fill= "gray", outline="")
    for y,row in enumerate(Labyrinth):
        for x, sym in enumerate(row):
            if sym == "1":
                canvas.create_rectangle(x * size,y * size,(x + 1) * size,(y + 1) * size,fill = "white",outline = "black")
            if sym == "?":
                canvas.create_rectangle(x * size,y * size,(x + 1) * size,(y + 1) * size,fill = "gray",outline = "")
            elif sym == "#":
                canvas.create_rectangle(x * size,y * size,(x + 1) * size,(y + 1) * size,fill = "black",outline = "")
            elif sym == "P":
                canvas.create_rectangle(x * size,y * size,(x + 1) * size,(y + 1) * size,fill = "red",outline = "")
            elif sym == "$":
                canvas.create_rectangle(x * size, y * size, (x + 1) * size, (y + 1) * size, fill="green", outline="")
draw()
window.bind("<KeyPress>",key_pressed)
window.mainloop()
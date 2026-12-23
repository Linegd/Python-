import copy
import tkinter as t
import math
from tkinter import *
from tkinter import ttk
import sys
from PIL import Image

sys.setrecursionlimit(999999)
Main = t.Tk()
W,H = 798,798
SizeMul = 1
SizeMul2 = 1
drawing = t.Canvas(Main,width = W * SizeMul / SizeMul2,height = H * SizeMul / SizeMul2)
drawing.pack()
Main.configure(bg = "#000000")
Main.geometry("1900x1000")
size = 4
YSize = round(H / size * SizeMul / SizeMul2)
XSize = round(W / size * SizeMul / SizeMul2)
size *= SizeMul2
Table = []
XPress = 405
YPress = 405
Color = "#000000"
BrushSize = 5
CanSave = True
SaveType = 0
CanLoad = True
LoadType = 0
TakePicture = True

for Y in range(YSize):
    Table.insert(Y,[])
    for X in range(XSize):
        Table[Y].insert(X,{"C":"#888888","ID":0})

TableSave = copy.deepcopy(Table)

def update():
    R,G,B = round(Red.scale.get()),round(Green.scale.get()),round(Blue.scale.get())
    Color = f"#{R:02X}{G:02X}{B:02X}"
    BrushSize = round(White.scale.get())
    global Table,CanSave,SaveType,CanLoad,LoadType,TakePicture
    EUse = 0
    if Hold:
        XP = max(min(round(XPress / size),XSize - 1),0)
        YP = max(min(round(YPress / size), YSize - 1), 0)
        if "space" in Hold:
            EUse = 1
        elif "f" in Hold:
            EUse = 2
        elif "q" in Hold:
            Pick = Table[YP][XP]["C"][1:]
            Red.scale.set(int(Pick[0:2],16))
            Green.scale.set(int(Pick[2:4], 16))
            Blue.scale.set(int(Pick[4:6], 16))
        elif "i" in Hold:
            Pick = Table[YP][XP]["C"][1:]
            Red.scale.set(255 - int(Pick[0:2], 16))
            Green.scale.set(255 - int(Pick[2:4], 16))
            Blue.scale.set(255 - int(Pick[4:6], 16))
        elif "p" in Hold:
            if "s" in Hold:
                EUse = 101
            elif "l" in Hold:
                EUse = 102
            else:
                EUse = 0
        elif "backspace" in Hold:
            EUse = -1
        elif "0" in Hold:
            EUse = 11
        elif "1" in Hold:
            EUse = 12
        elif "2" in Hold:
            EUse = 13
        elif "3" in Hold:
            EUse = 14
        elif "4" in Hold:
            EUse = 15
        elif "5" in Hold:
            EUse = 16
        elif "6" in Hold:
            EUse = 17
        elif "7" in Hold:
            EUse = 18
        elif "8" in Hold:
            EUse = 19
        elif "9" in Hold:
            EUse = 20
        if EUse > 10 and EUse < 100:
            if "l" in Hold:
                EUse += 10
            elif not "s" in Hold:
                EUse = 0

        if EUse < 100:
            if EUse <= 20:
                if EUse <= 10:
                    if EUse != 0:
                        CanSave = True
                        CanLoad = True
                        TakePicture = True
                        if EUse >= 1:
                            if EUse == 1:
                                for BX in range(-round(BrushSize / 2 + 0.25) + 1,round(BrushSize / 2 + 0.75)):
                                    for BY in range(-round(BrushSize / 2 + 0.25) + 1,round(BrushSize / 2 + 0.75)):
                                        XPlace, YPlace = XP + BX,YP + BY
                                        if YPlace >= 0 and XPlace >= 0:
                                            draw(XPlace,YPlace,Color)
                            else:
                                draw(XP,YP,Color,True)
                        else:
                            draw(1000,0,0)
                else:
                    if CanSave == True or SaveType != EUse:
                        SaveType = EUse
                        CanSave = False
                        with open("Save" + str(EUse - 11) + ".txt","w") as file:
                            for row in Table:
                                write = ""
                                for obj in row:
                                    if obj["ID"] != 0:
                                        write = write + "," + obj["C"][1:] + "I" + str(obj["ID"])
                                    else:
                                        write = write + ",888888I0"
                                file.write(write[1:] + "\n")

                        print("Сохранён в файле " + str(EUse - 11) + "!")
            else:
                if CanLoad == True or LoadType != EUse:
                    draw(999,0,0)
                    LoadType = EUse
                    CanLoad = False
                    XL,YL = 0,0
                    Table = []
                    with open("Save" + str(EUse - 21) + ".txt", "r") as file:
                        for row in file:
                            Table.insert(YL,[])
                            XL = 0
                            Tab = row.split(",")
                            for x in range(len(Tab)):
                                Tab[x] = Tab[x].split("I")
                                ColL,IDL = "#" + Tab[x][0],int(Tab[x][1])
                                if IDL != 0:
                                    ID = drawing.create_rectangle(XL * size, YL * size, (XL + 1) * size, (YL + 1) * size,fill=ColL, outline="")
                                else:
                                    ID = 0
                                Table[YL].insert(XL, {"C": ColL, "ID": ID})
                                XL += 1
                            YL += 1
                    TakePicture = True
                    print("Загружен файл " + str(EUse - 21) + "!")
        else:
            if TakePicture:
                TakePicture = False
                if EUse == 101:
                    WT = len(Table[0])
                    HT = len(Table)
                    Img = Image.new("RGB", (WT, HT))
                    for y,row in enumerate(Table):
                        for x,cell in enumerate(row):
                            PColor = cell["C"]
                            Img.putpixel((x, y), tuple(
                                int(PColor[i:i + 2], 16)
                                for i in range(1,6,2)
                            ))
                    Img = Img.resize((Img.width, Img.height))
                    Img.save("drawsave.png")
                    print("Рисунок сохранён!")
                else:
                    Img = Image.open("drawload.png").convert("RGB")
                    for YL in range(YSize):
                        for XL in range(XSize):
                            XU = round(Img.width * XL / XSize)
                            YU = round(Img.height * YL / YSize)
                            R,G,B = Img.getpixel((XU, YU))
                            ColL = f"#{R:02X}{G:02X}{B:02X}"
                            if Table[YL][XL]["ID"] != 0:
                                drawing.delete(Table[YL][XL]["ID"])
                            ID = drawing.create_rectangle(XL * size, YL * size, (XL + 1) * size, (YL + 1) * size,fill=ColL, outline="")
                            Table[YL][XL] = {"C": ColL, "ID": ID}
                    print("Картинка загружена!")
    drawing.after(round((1 + BrushSize / 10) ** 2),update)

def draw(x,y,color,fill = False,colorfill = False,D = 0):
    global Table
    if not fill:
        if x < 999:
            try:
                ID = drawing.create_rectangle(x * size, y * size, (x + 1) * size, (y + 1) * size, fill=color, outline="")
                if Table[y][x]["C"] != 0:
                    drawing.delete(Table[y][x]["ID"])
                Table[y][x] = {"C":color,"ID":ID}
            except:
                a = 1
        else:
            drawing.delete("all")
            drawing.create_rectangle(-1900,-1900,1900,1900,fill = "#888888")
            Table = copy.deepcopy(TableSave)
    else:
        if Table[y][x]["C"] != colorfill:
            if not colorfill:
                colorfill = Table[y][x]["C"]
                ID = drawing.create_rectangle(x * size, y * size, (x + 1) * size, (y + 1) * size, fill=color,outline="")
                Table[y][x] = {"C": color, "ID": ID}
                draw(x, y, color, True, colorfill)
            for R in range(4):
                Ang = math.radians(R * 90)
                XC,YC = x + round(math.cos(Ang)),y + round(math.sin(Ang))
                if XC >= 0 and XC < XSize and YC >= 0 and YC < YSize:
                    if Table[YC][XC]["C"] == colorfill:
                        drawing.delete(Table[YC][XC]["ID"])
                        ID = drawing.create_rectangle(XC * size, YC * size, (XC + 1) * size, (YC + 1) * size, fill=color,outline="")
                        Table[YC][XC] = {"C":color,"ID":ID}
                        draw(XC,YC,color,True,colorfill,D + 1)


def mouse_move(event):
    global XPress,YPress
    XPress,YPress = event.x, event.y

Main.bind("<Motion>", mouse_move)
Hold = set()
def Down(Key):
    Hold.add(Key.keysym.lower())

def Up(Key):
    Hold.discard(Key.keysym.lower())

Main.bind("<KeyPress>", Down)
Main.bind("<KeyRelease>", Up)

draw(1000,0,0)
Style = ttk.Style()
Style.configure("Red.TLabel",foreground = "red",background = "black",font = ("Arial",10))
Style.configure("Green.TLabel",foreground = "green",background = "black",font = ("Arial",10))
Style.configure("Blue.TLabel",foreground = "blue",background = "black",font = ("Arial",10))
Style.configure("White.TLabel",foreground = "white",background = "black",font = ("Arial",10))

Red = ttk.LabeledScale(from_ = 0,to = 255)
Red.pack()
Red.place(x = 400,y = 810)
Red.label.configure(style = "Red.TLabel")
Green = ttk.LabeledScale(from_ = 0,to = 255)
Green.pack()
Green.place(x = 700,y = 810)
Green.label.configure(style = "Green.TLabel")
Blue = ttk.LabeledScale(from_ = 0,to = 255)
Blue.pack()
Blue.place(x = 1000,y = 810)
Blue.label.configure(style = "Blue.TLabel")
White = ttk.LabeledScale(from_ = 1,to = 100)
White.pack()
White.place(x = 1200,y = 810)
White.label.configure(style = "White.TLabel")

Red.scale.set(0)
Green.scale.set(0)
Blue.scale.set(0)
White.scale.set(3)

update()
drawing.mainloop()

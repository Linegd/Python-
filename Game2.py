import copy
import tkinter as t
import random

Main = t.Tk()
drawing = t.Canvas(Main,width = 808,height = 808)
drawing.pack()
Main.geometry("810x810")
Main.configure(bg = "#1F1F1F")
YSize = 81
XSize = 81
size = 10
Table = []
XPress = 405
YPress = 405
Colors = ["gray","blue","#505050","green","yellow","#444444","#AA0000","#AAAAAA","#99EE99","#0077FF","#CCCCCC","#5500AA","#503000","#AA44FF"]
Elements = [0,1,2,3,4,5,6,7,8,9]
BrushSize = 3
for Y in range(YSize):
    Table.insert(Y,[])
    for X in range(XSize):
        Table[Y].insert(X,0)

TableSave = copy.deepcopy(Table)

def update():
    global Table
    EUse = -1
    if Hold:
        XP = max(min(round(XPress / size),XSize - 1),0)
        YP = max(min(round(YPress / size), YSize - 1), 0)
        if "backspace" in Hold:
            Table = copy.deepcopy(TableSave)
        elif "0" in Hold:
            EUse = 0
        elif "1" in Hold:
            EUse = 1
        elif "2" in Hold:
            EUse = 2
        elif "3" in Hold:
            EUse = 3
        elif "4" in Hold:
            EUse = 4
        elif "5" in Hold:
            EUse = 5
        elif "6" in Hold:
            EUse = 6
        elif "7" in Hold:
            EUse = 7
        elif "8" in Hold:
            EUse = 8
        elif "9" in Hold:
            EUse = 9
        elif "q" in Hold:
            EUse = 10
        elif "w" in Hold:
            EUse = 11
        elif "e" in Hold:
            EUse = 12
        elif "r" in Hold:
            EUse = 13
        if EUse != -1:
            for BX in range(-round(BrushSize / 2 + 0.25) + 1,round(BrushSize / 2 + 0.75)):
                for BY in range(-round(BrushSize / 2 + 0.25) + 1,round(BrushSize / 2 + 0.75)):
                    XPlace, YPlace = XP + BX,YP + BY
                    if YPlace >= 0 and XPlace >= 0:
                        try:
                            Table[YPlace][XPlace] = EUse
                        except:
                            a = 1
    for y in range(YSize):
        for x in range(XSize):
            Table[y][x] = abs(Table[y][x])
            if Table[y][x] == 9999:
                Table[y][x] = 0


    for y in range(YSize - 1,-1,-1):
        for x in range(XSize - 1,-1,-1):
            element = Table[y][x]
            if element > 0:
                XR = random.choice([-1,1])
                Pos = random.choice([[0,1],[1,1],[1,0],[1,-1],[0,-1],[-1,-1],[-1,0],[-1,1]])
                if element == 1 or element == 3 or element == 11:
                    if not Move(x,y,[[0,1]],element):
                        if Move(x, y, [[0, 1], [XR, 0], [-XR, 0]], element):
                            Move(x, y,[[0,1]], element)
                elif element == 4 or element == 5:
                    if not Move(x, y, [[0, 1]], element):
                        if CanMove(x,y,[[XR,0]],element):
                            Move(x, y, [[XR, 1]], element)
                        else:
                            if CanMove(x, y, [[-XR, 0]], element):
                                Move(x, y, [[-XR, 1]], element)
                            else:
                                Move(x, y, [[-XR, 0], [XR, 0]], element)
                elif element == 6:
                    Move(x,y,[Pos],element)
                elif element == 7 or element == 8 or element == 13:
                    if not Move(x, y, [[0, -1]], element):
                        if Move(x, y, [[0, -1], [XR, 0], [-XR, 0]], element):
                            Move(x, y, [[0, -1]], element)
    draw()
    drawing.after(16,update)

def Move(x,y,Pos,E):
    for Try in Pos:
        x2 = x + Try[0]
        y2 = y + Try[1]
        if x2 >= 0 and y2 >= 0:
            try:
                if Table[y2][x2] != 0:
                    E2 = abs(Table[y2][x2])
                    if E != E2:
                        if (E == 1 and E2 == 6) or (E == 6 and E2 == 1):
                            Table[y][x] = 7
                            Table[y2][x2] = 0
                        elif (E == 3 and E2 == 6) or (E == 6 and E2 == 3):
                            Table[y][x] = 8
                            Table[y2][x2] = 0
                        elif (E == 6 and E2 == 11) or (E == 11 and E2 == 6):
                            Table[y][x] = 13
                            Table[y2][x2] = 0
                        elif E == 3 and E2 == 12:
                            Table[y2][x2] = -9999
                        elif E == 1 and E2 == 9:
                            Table[y][x] = 9
                            return
                        elif E == 6 and E2 == 5:
                            Table[y2][x2] = 6
                        elif E == 6 and E2 == 12:
                            Table[y2][x2] = 6
                        elif E == 6 and E2 == 9:
                            Table[y][x] = 1
                            Table[y2][x2] = 0
                            return
                        elif E == 7 and E2 == 9:
                            Table[y][x] = 1
                            return
                        elif E == 13 and E2 == 9:
                            Table[y][x] = 11
                            return
                        elif E == 8 and E2 == 9:
                            Table[y][x] = 3
                            return
                        elif E == 6 and E2 == 4:
                            Table[y2][x2] = 10
                        elif E == 11 and E2 == 2:
                            Table[y2][x2] = -9999
                        elif (E == 3 and E2 == 11) or (E == 11 and E2 == 3):
                            Table[y][x] = 1
                            Table[y2][x2] = 0
                else:
                    Table[y][x] = 0
                    Table[y2][x2] = -E
                    return True
            except:
                a = 1

    return False

def CanMove(x,y,Pos,E):
    for Try in Pos:
        x2 = x + Try[0]
        y2 = y + Try[1]
        if y2 >= 0 and y2 < YSize and x2 >= 0 and x2 < XSize:
           if Table[y2][x2] == 0:
               return True
    return False

def draw():
    global Table
    drawing.delete("all")
    drawing.create_rectangle(-1900,-1900,1900,1900,fill = "#000000")
    for y,row in enumerate(Table):
        for x, sym in enumerate(row):
            sym = abs(sym)
            if sym > 0 and sym < 99:
                drawing.create_rectangle(x * size,y * size,(x + 1) * size,(y + 1) * size,fill = Colors[sym],outline = "")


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

draw()
update()
drawing.mainloop()

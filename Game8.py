import sounddevice as sd
import numpy as np
import tkinter as t
import math
from tkinter import *
from tkinter import ttk

Main = t.Tk()
W,H = 1000,1000
drawing = t.Canvas(Main,width = W,height = H)
drawing.pack()
Main.configure(bg = "#000000")
Main.geometry("1000x1000")

Sample = 44100
Block = 512
Freq = 440
Vol  = 0.25
Wave = 3
Phase = 0
XPress,YPress = 0,0

def Sound(Data,Frames, Time , Status):
    global Sample,Block,Freq,Vol,Phase,XPress,YPress
    Freq = (2 + XPress) * 10
    Sample = (1011 - YPress) * 40
    Ps = (Phase + (2 * np.pi * Freq / Sample) * np.arange(Frames)) / 100
    if Wave == 1:
        Sms = np.sin(Ps) * 3
    elif Wave == 2:
        Sms = np.sign(np.sin(Ps))
    elif Wave == 3:
        Sms = (2 / np.pi) * np.arcsin(np.sin(Ps) * np.pi / 2)
    elif Wave == 4:
        Sms = (1000 ** (Ps / 5)) % 1
    elif Wave == 5:
        Sms = ((1 + np.tan(100 * Ps)) ** 12) % 5 / 2
    elif Wave == 6:
        Sms = np.sin(Ps ** 2) * 10
    else:
        Sms = np.zeros(Frames)
    Sms *= Vol
    Data[:, 0] = Sms
    Phase = Ps[-1] + 2 * np.pi * Freq / Sample
    Phase = Phase % 2 * np.pi

def Update():
    global Phase
    Phase += 0.5
    Main.after(16,Update)

Stream = sd.OutputStream(samplerate = Sample,channels = 1,blocksize = Block,callback = Sound)
Stream.start()

def Mouse(event):
    global XPress,YPress
    XPress,YPress = event.x, event.y

drawing.create_rectangle(-1900, -1900, 1900, 1900, fill="#666666")
Main.bind("<Motion>", Mouse)

Update()

Main.mainloop()

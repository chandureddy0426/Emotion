
from tkinter import *

parent = Tk()

redbutton = Button(parent, text="red", fg="red")
redbutton.pack()

greenbutton = Button(parent, text="green", fg="green")
greenbutton.pack(side=RIGHT)

bluebutton = Button(parent, text="blue", fg="blue")
bluebutton.pack(side=TOP)

blackbutton = Button(parent, text="black", fg="black")
blackbutton.pack(side=BOTTOM)

parent.mainloop()



            grid() method

from tkinter import*
parent = Tk()
name=Label(parent,text="name").grid(row=0,column=0)
e1=Entry(parent).grid(row=0,column=1)
password=Label(parent,text="password").grid(row=1,column=0)
e2=Entry(parent).grid(row=1,column=1)
submit=Button(parent,text="submit").grid(row=4,column=0)
parent.mainloop()



      place method()
import tkinter as tk

top = Tk()
top.geometry("400x250")
name = tk.Label(top, text="Name")
name.place(x=30, y=50)
email = tk.Label(top, text="Email")
email.place(x=30, y=90)
password = tk.Label(top, text="Password")
password.place(x=30, y=130)
e1 = tk.Entry(top)
e1.place(x=100, y=50)
e2 = tk.Entry(top)
e2.place(x=100, y=90)
e3 = tk.Entry(top, show="*")
e3.place(x=100, y=130)
top.mainloop()
import tkinter as t
f=t.Tk()
f.geometry('800x500')
def show(r):
    a=float (t1.get())
    b=float (t2.get())
    if r==1:
       re=a+b
    elif r==2:
       re=a-b
    
    elif r==3:
       re=a*b
    else:
       re=a/b

    res.config(text="result is :"+str(re))
    
     
    
f.title("mimi calculator")
t.Label(f,text="enter first no",font=("verdana",10,"bold")).place(x=20,y=15)
t1=t.Entry(f,width=30)
t1.place(x=150,y=20)
t.Label(f,text="enter first no",font=("verdana",10,"bold")).place(x=20,y=60)
t2=t.Entry(f,width=30)
t2.place(x=150,y=65)
t.Button(f,text="ADD",width=8,command=lambda:show(1)).place(x=30,y=120)
t.Button(f,text="SUB",width=8,command=lambda:show(2)).place(x=105,y=120)
t.Button(f,text="MUL",width=8,command=lambda:show(3)).place(x=180,y=120)
t.Button(f,text="DIV",width=8,command=lambda:show(4)).place(x=255,y=120)
res=t.Label(f)
res.place(x=40,y=180)

f.mainloop()


# import tkinter as t
# f=t.Tk()
# f.geometry('400x300')
# f.title("NOTEBOOK")

# t1=t.Text(f,width=50,height=5)
# t1.place(x=10,y=20)
# t.Button(f,text="WORD",width=8,bg='red').place(x=30,y=120)
# t.Button(f,text="CHAR",width=8,bg='red').place(x=150,y=120)
# t.Button(f,text="SENT",width=8,bg='red').place(x=280,y=120)

# f.mainloop()

# import tkinter as t
# f=t.Tk()
# f.geometry('300x350')
# f.title("CALCULTOR")

# t1=t.Text(f,width=35,height=5)
# t1.place(x=10,y=20)
# t.Button(f,text="%",width=6).place(x=30,y=120)
# t.Button(f,text="CE",width=6).place(x=90,y=120)
# t.Button(f,text="C",width=6).place(x=150,y=120)
# t.Button(f,text="x",width=6).place(x=210,y=120)
# t.Button(f,text="1/x",width=6).place(x=30,y=150)
# t.Button(f,text="x2",width=6).place(x=90,y=150)
# t.Button(f,text="2x",width=6).place(x=150,y=150)
# t.Button(f,text="/",width=6).place(x=210,y=150)
# t.Button(f,text="7",width=6).place(x=30,y=180)
# t.Button(f,text="8",width=6).place(x=90,y=180)
# t.Button(f,text="9",width=6).place(x=150,y=180)
# t.Button(f,text="*",width=6).place(x=210,y=180)
# t.Button(f,text="4",width=6).place(x=30,y=210)
# t.Button(f,text="5",width=6).place(x=90,y=210)
# t.Button(f,text="6",width=6).place(x=150,y=210)
# t.Button(f,text="-",width=6).place(x=210,y=210)
# t.Button(f,text="1",width=6).place(x=30,y=240)
# t.Button(f,text="2",width=6).place(x=90,y=240)
# t.Button(f,text="3",width=6).place(x=150,y=240)
# t.Button(f,text="+",width=6).place(x=210,y=240)
# t.Button(f,text="+/-",width=6).place(x=30,y=270)
# t.Button(f,text="0",width=6).place(x=90,y=270)
# t.Button(f,text=".",width=6).place(x=150,y=270)
# t.Button(f,text="=",width=6).place(x=210,y=270)




# f.mainloop()

# import tkinter as t
# from tkinter import ttk
# f=t.Tk()
# f.geometry('350x400')
# f.title("mimi calculator")
# t.Label(f,text="Employee name",font=("verdana",10,"bold")).place(x=20,y=15)
# t1=t.Entry(f,width=30)
# t1.place(x=150,y=20)
# t.Label(f,text="contact no",font=("verdana",10,"bold")).place(x=20,y=60)
# t2=t.Entry(f,width=30)
# t2.place(x=150,y=65)
# t.Label(f,text="gender",width=8).place(x=30,y=120)
# p=t.IntVar()
# t.Radiobutton(f,text="male",width=8,value=1).place(x=105,y=120)
# t.Radiobutton(f,text="female",width=8,value=2).place(x=180,y=120)
# t.Radiobutton(f,text="other",width=8,value=3).place(x=255,y=120)
# t.Label(f,text="position",width=12).place(x=30,y=160)
# t.Checkbutton(f,text="analyst",width=8).place(x=40,y=200)
# t.Checkbutton(f,text="manager",width=8).place(x=120,y=200)
# t.Checkbutton(f,text="cleark",width=8).place(x=200,y=200)
# t.Label(f,text="state",font=("verdana",10,"bold")).place(x=20,y=250)
# V=['bihar','up','mp','wb']

# ttk.Combobox(f,width=30,values=V).place(x=80,y=255)


# t.Label(f,text="address",font=("verdana",10,"bold")).place(x=20,y=290)
# t1=t.Entry(f,width=30)
# t1.place(x=120,y=290,height=20)
# t.Button(f,text="submit").place(x=120,y=330)
# t.Button(f,text="reset").place(x=200,y=330)
# res=t.Label(f)
# res.place(x=40,y=180)

# f.mainloop()

    
# import tkinter as t
# from tkinter import ttk
# f=t.Tk()
# f.geometry('400x300')
# f.title("mimi bill")
# t.Label(f,text="current reading",font=("verdana",10,"bold")).place(x=20,y=15)
# t1=t.Entry(f,width=30)
# t1.place(x=150,y=20)
# t.Label(f,text="previous reading",font=("verdana",10,"bold")).place(x=20,y=60)
# t2=t.Entry(f,width=30)
# t2.place(x=150,y=65)
# bill=t.IntVar()
# bill.set(1)
# r1=t.Radiobutton(f,text="commercial(9/unit)",value=1,variable=bill)
# r1.place(x=50,y=120)
# r2=t.Radiobutton(f,text="residential(5/unit)",value=2,variable=bill)
# r2.place(x=200,y=120)
# t.Button(f,text="calculate",width=10).place(x=120,y=160)
# t.Label(f,text="current reading",font=("verdana",10,"bold")).place(x=20,y=200)
# t3=t.Entry(f,width=30)
# t3.place(x=150,y=205)
# t.Label(f,text="total bill amount is rs.........",font=("verdana",10,"bold")).place(x=40,y=250)


# res=t.Label(f)
# res.place(x=40,y=180)

# f.mainloop()
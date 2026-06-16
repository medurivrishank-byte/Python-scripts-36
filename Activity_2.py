from tkinter import *
from datetime import date
window=Tk()
window.title("Getting started with widgets")
window.geometry("300x500")
lbl=Label(text="hello from tkinter",fg="white",bg="#128F06",height=3,width=300)
name_lbl=Label(text="full name",bg="#8F0942")
name_entry=Entry()
text_box=Text(height=3)
def display():
    name=name_entry.get()
    global message
    message="Welcome to the tkinter application! \nTodays date is:"
    greet="hello "+name+"\n"
    text_box.insert(END,greet)
    text_box.insert(END,message)
    text_box.insert(END,date.today())
btn=Button(text="begin",command=display,bg="#f0F720",fg="#9F5863",height=1)
lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()
window.mainloop()
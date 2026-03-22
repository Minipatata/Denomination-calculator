import tkinter as tk
from tkinter import messagebox
window=tk.Tk()
def calculate():
    amount=int(entry_amount.get())
    if amount<0:
        messagebox.showerro("Error","Error in amount! Check Again")
    denominations=[1000,500,200,100,50,20,10,5,2,1]
    result.delete("1.0",tk.END)
    for note in denominations:
        count=amount//note
        if count>0:
            result.insert(tk.END,f"{note}x{count}\n")
        amount=amount%note
window.title("Denominations calculator")
window.geometry(("400x400"))
l=tk.Label(window,text="Enter the amount")
l.pack(pady=5)
entry_amount=tk.Entry(window)
entry_amount.pack(pady=5)
btn=tk.Button(window,text="Enter the amount",command=calculate)
btn.pack(pady=5)
result=tk.Text(window,height=20,width=20)
result.pack()
window.mainloop()
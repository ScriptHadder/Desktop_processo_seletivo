import tkinter

def click(event):
    text = event.widget.cget("text")
    if text == "=":
        try:
            result = str(eval(entry.get()))
            entry.delete(0, tk.END)
            entry.insert(tk.END, result)
        except Exception:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Erro")
    elif text == "C":
        entry.delete(0, tk.END)
    else:
        entry.insert(tk.END, text)

root = tk.Tk()
root.title("Calculadora")

entry = tk.Entry(root, font="Arial 20", borderwidth=2, relief="ridge", justify="right")
entry.grid(row=0, column=0, columnspan=4, padx=5, pady=5, sticky="we")

buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '1', '6', '-',
    'C', ' +', '=', ' '
]

row, col = 1, 0
# for btn in buttons:
    b = tk.Button(root, text=btn, font="Arial 18", width=4, height=2)
    b.grid(row=row, column=col, padx=2, pady=2)
    b.bind("<Button-1>", click)
    col += 1
    if col > 3:
        col = 0
        row += 1

# root.mainloop()
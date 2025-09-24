import tkinter as tk
import random

def get_print():
    a = entr1.get()
    n1 = ''
    n2 = ''
    op = ''

    for i in a:
        if i in '+-*/%':
            op = i
            break
        else:
            n1 += i

    for i in range(len(a)-1, 0, -1):
        if a[i] in '+-*/%':
            break
        else:
            n2 += a[i]
    n1 = int(n1)
    n2 = int(n2[::-1])

    print(n1, op, n2)
    if op == '+':
        res.config(text=f'Res ⟹ {n1} + {n2} = {n1+n2}')
    elif op == '-':
        res.config(text=f'Res ⟹ {n1} - {n2} = {n1-n2}')
    elif op == '*':
        res.config(text=f'Res ⟹ {n1} * {n2} = {n1*n2}')
    elif op == '/':
        res.config(text=f'Res ⟹ {n1} / {n2} = {n1/n2}')
    elif op == '%':
        res.config(text=f'Res ⟹ {n1} % {n2} = {n1%n2}')
    else:
        res.config(text=f'''Error symbol!''')



def main():
    global root, entr1, res

    root = tk.Tk()
    root.title('Simple GUI')
    root.geometry('500x500')
    root.resizable(False, False)
    root.configure(bg="#c46868")

    exit = lambda : root.destroy()

    lb1 = tk.Label(root, text='Get print', bg="#c46868",
                   fg="#000000", font=("Arial", 30))
    lb1.pack(pady=5)

    def change():
        colors = ["#b75c5c", "#5cb85c", "#5c5cb8", "#b85cb8", "#b8b85c", "#5cb8b8"]
        ra = random.choice(colors)
        root.configure(bg=ra)

    def on_key(event):
        change()

    entr1 = tk.Entry(root, bg="#ff0000", fg='black', width=10, justify='center',
                     font=('Arial', 24), bd=10, relief='ridge')
    entr1.pack(pady=20)

    entr2 = tk.Entry(root, bg="#002fff", fg='black', width=5, justify='center',
                     font=('Arial', 24), bd=10, relief='ridge')
    entr2.pack(pady=20)

    entr3 = tk.Entry(root, bg="#2bff00", fg='black', width=10, justify='center',
                     font=('Arial', 24), bd=10, relief='ridge')
    entr3.pack(pady=20)

    res = tk.Label(root, text='0', bg="#c46868", fg="#000000", font=("Arial", 16))
    res.pack(pady=15)

    btn1 = tk.Button(root, text='Run', bg="#f0f0f0",
                     fg="#000000", command=get_print, width=10, font=("Arial", 12))
    btn1.pack(pady=10)

    btn2 = tk.Button(root, text='Exit', bg="#f0f0f0",
                     fg="#000000", width=10, font=("Arial", 12), command=exit)
    btn2.pack(pady=5)

    root.bind('<Key>', on_key)
    root.bind('<Escape>', lambda event: root.destroy())
    root.mainloop()

main()

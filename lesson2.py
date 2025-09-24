import tkinter as tk


def main():
    global root,entr1

    root = tk.Tk()
    root.title('Simple GUI')
    root.geometry('500x500')
    root.resizable(False, False)
    root.configure(bg="red")

    exit = lambda : root.destroy()
    get_print = lambda: print(entr1.get())

    lb1 = tk.Label(root, text = 'Get print', bg="#c46868", 
                     fg="#000000", font=("Arial", 30))
    lb1.pack(pady= 5)

    entr1= tk.Entry(root, bg="#5e5b5b", fg='black', width=10, justify='center', 
                    font=('Arial', 24), bd=10, relief='ridge')
    entr1.pack()

    btn1 = tk.Button(root, text = 'Run', bg="#f0f0f0", 
                     fg="#000000", command=get_print, width=10, font=("Arial", 12))
    btn1.pack(pady= 100)


    btn2 = tk.Button(root, text = 'Exit', bg="#f0f0f0", 
                     fg="#000000", width=10, font=("Arial", 12), command=exit)
    btn2.pack(pady= 20)

    root.bind('<Escape>', lambda event: root.destroy())
    root.mainloop()


main()
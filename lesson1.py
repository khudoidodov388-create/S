import tkinter as tk
from PIL import Image

class MyApp(tk.Tk):
    cnt = 1
    def __init__(self):
        super().__init__()
        self.title('Python 1')
        self.geometry('400x400')  
        self.config(bg='#9b52ba')  
        self.labels()
        self.buttons()

        

    def exit_app(self):
        self.destroy()

    def click(self):
        print(f'{self.cnt} clicked')
        self.cnt += 1

    def red_color(self):
        self.config(bg='red')

    def geen_color(self):
        self.config(bg='green')

    def blue_color(self):
        self.config(bg='blue')

    def yellow_color(self):
        self.config(bg='yellow')

    def black_color(self):
        self.config(bg='black')

    def purple_color(self):
        self.config(bg='purple')

    def brown_color(self):
        self.config(bg='brown')

    def pink_color(self):
        self.config(bg='pink')

    

    def labels(self):
        lbl1 = tk.Label(self, justify="right", text='Salom', bg='black', fg='red', font=('Algerian', 24))
        lbl1.pack()

    def buttons(self):
        btn1 = tk.Button(self, text='click me', bg='#2fabd4', command=self.click, font=('Arial Black', 14), width=10)
        btn1.pack()
        btn2 = tk.Button(self, text='exit', bg='#04ac98', command=self.exit_app, font=('Arial Black', 14), width=10)
        btn2.pack()
        red = tk.Button(self, text='Red', bg='#b70c70', command=self.red_color, font=('Arial Black', 14), width=10)
        red.pack()
        grn = tk.Button(self, text='Green', bg='#50807e', command=self.geen_color, font=('Arial Black', 14), width=10)
        grn.pack()
        blue = tk.Button(self, text='Blue', bg='blue', command=self.blue_color, font=('Arial Black', 14), width=10)
        blue.pack()
        yellow = tk.Button(self, text='Yellow', bg='yellow', command=self.yellow_color, font=('Arial Black', 14), width=10)
        yellow.pack()
        black = tk.Button(self, text='Black', bg='white', command=self.black_color, font=('Arial Black', 14), width=10)
        black.pack()
        purple = tk.Button(self, text='Purple', bg='purple', command=self.purple_color, font=('Arial Black', 14), width=10)
        purple.pack()
        brown = tk.Button(self, text='Brown', bg='brown', command=self.brown_color, font=('Arial Black', 14), width=10)
        brown.pack()
        pink = tk.Button(self, text='Pink', bg='pink', command=self.pink_color, font=('Arial Black', 14), width=10)
        pink.pack()

    def run_app(self):
        self.mainloop()

app = MyApp()
app.run_app()

import tkinter as tk

class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculator")
        self.geometry("400x600")
        self.equation = ""
        self.result_var = tk.StringVar()
        self.result_var.set("0")
        self.create_widgets()

    def create_widgets(self):
        result_label = tk.Label(self, textvariable=self.result_var, font=("Segoe UI", 30), anchor="e", bg="#222222", fg="#ffffff")
        result_label.pack(expand=True, fill="both")

        buttons_frame = tk.Frame(self)
        buttons_frame.pack(expand=True, fill="both")

        buttons = [
            ["C", "←", "%", "/"],
            ["7", "8", "9", "*"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["±", "0", ".", "="]
        ]

        for row in buttons:
            row_frame = tk.Frame(buttons_frame)
            row_frame.pack(expand=True, fill="both")
            for button in row:
                btn = tk.Button(row_frame, text=button, font=("Segoe UI", 20), bg="black", fg="#ffffff", relief="flat", command=lambda b=button: self.on_button_click(b))
                btn.pack(side="left", expand=True, fill="both", padx=1, pady=1)

    def on_button_click(self, button):
        if button == "C":
            self.equation = ""
            self.result_var.set("0")
        elif button == "←":
            self.equation = self.equation[:-1]
            self.result_var.set(self.equation if self.equation else "0")
        elif button == "=":
            try:
                result = str(eval(self.equation))
                self.result_var.set(result)
                self.equation = result
            except:
                self.result_var.set("Error")
                self.equation = ""
        elif button == "±":
            if self.equation:
                if self.equation[0] == "-":
                    self.equation = self.equation[1:]
                else:
                    self.equation = "-" + self.equation
                self.result_var.set(self.equation)
        else:
            self.equation += button
            self.result_var.set(self.equation)

if __name__ == "__main__":
    app = Calculator()
    app.mainloop()

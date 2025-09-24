import tkinter as tk

def draw_circle(canvas):
    canvas.create_oval(100, 100, 300, 300, outline='blue', width=3)

def draw_square(canvas):
    canvas.create_rectangle(100, 100, 300, 300, outline='green', width=3)

def draw_line(canvas):
    canvas.create_line(100, 200, 300, 200, fill='orange', width=3)

def draw_all(canvas):
    draw_circle(canvas)
    draw_square(canvas)
    draw_line(canvas)

root = tk.Tk()
root.title("4 Canvas Fullscreen")
root.attributes('-fullscreen', True)

frames = []
canvases = []
draw_funcs = [draw_circle, draw_square, draw_line, draw_all]

for i in range(4):
    frame = tk.Frame(root, bg="#111827", bd=2, relief="ridge")
    frame.grid(row=i//2, column=i%2, sticky="nsew", padx=5, pady=5)
    canvas = tk.Canvas(frame, bg="#0f172a")
    canvas.pack(fill="both", expand=True)
    canvas.create_text(20, 20, text=f"{i+1}", fill="white", font=("Arial", 16, "bold"))
    draw_funcs[i](canvas)
    frames.append(frame)
    canvases.append(canvas)

for i in range(2):
    root.grid_rowconfigure(i, weight=1)
    root.grid_columnconfigure(i, weight=1)

root.mainloop()

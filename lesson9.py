# import tkinter as tk
# from tkinter import ttk, messagebox
# import google.generativeai as genai
# import os

# class MyArtificialIntelligenceApp(tk.Tk):
#     def init(self):
#         super().init()
#         self.title("Cosmos AI")
#         self.geometry("600x700")
#         self.resizable(False, False)
#         self.configure(bg="#0A0A2A")  
#         self.bind("<Escape>", lambda _: self.destroy())

#         self.style = ttk.Style()
#         self.style.theme_use('clam')
#         self.style.configure(
#             "Cosmic.TButton",
#             font=("Orbitron", 12, "bold"),
#             background="#8B0000",
#             foreground="#FFFFFF",
#             padding=6,
#         )
#         self.style.map(
#             "Cosmic.TButton",
#             background=[("active", "#A52A2A")]
#         )
#         self.create_entries()

#     def create_entries(self):
#         self.entr2 = tk.Text(self,width=60,height=25,font=("Orbitron", 12, "italic"), 
#             bg="#1C2526",  
#             fg="#FFFFFF", 
#             bd=3,
#             relief="sunken",
#             wrap="word",
#             insertbackground="white", 
#         )
#         self.entr2.place(x=25, y=20)

#         self.entr1 = tk.Text(self,width=50,height=2,font=("Orbitron", 14, "bold"),
#             bg="#1C2526",
#             fg="#FFFFFF",
#             bd=3,
#             relief="sunken",
#             insertbackground="white",
#         )
#         self.entr1.place(x=25, y=600)

#         send_btn = ttk.Button(
#             self,
#             text="Send ⬆️",
#             style="Cosmic.TButton",
#             command=self.send_message,
#         )
#         send_btn.place(x=450, y=610)
#         self.entr1.bind("<Return>",  lambda _: self.send_message())

#         def clear_1():
#             self.entr1.delete("1.0", tk.END)

#         def clear_2():
#             self.entr2.delete("1.0", tk.END)

#         clear_btn1 = tk.Button(self, text="Clear 1 ⬆️",font=('Arial', 14, 'bold'),
#                 width=12,
#                 height=2,
#                 bg="#549719",      
#                 fg='white',        
#                 activebackground="#325b34", 
#                 relief='raised',
#                 bd=3,                
#                 cursor='hand2',  command=clear_2)
#         clear_btn1.place(x=25, y=520)

#         clear_btn2 = tk.Button(self, text="Clear 2 ⬇️",font=('Arial', 14, 'bold'),
#                 width=12,
#                 height=2,
#                 bg="#549719",      
#                 fg='white',        
#                 activebackground="#325b34", 
#                 relief='raised',
#                 bd=3,                
#                 cursor='hand2',  command=clear_1)
#         clear_btn2.place(x=420, y=520)

#     def send_message(self):
#         sms = self.entr1.get('1.0', tk.END).strip()
#         if not sms:
#             return
    
#         genai.configure(api_key='AIzaSyBgXkNkhIKDTpNXHQ6O5GDn0sM7YjivK1U')
#         model = genai.GenerativeModel("gemini-1.5-flash")
    
#         response = model.generate_content(sms)
#         answer = response.text

#         self.entr2.insert("1.0", "\n" + "-"*107 + "\n")
#         self.entr2.insert("1.0", answer + "\n")
        
#         self.entr1.delete("1.0", tk.END)

        

# ai = MyArtificialIntelligenceApp()
# ai.mainloop()






import tkinter as tk
from tkinter import ttk, messagebox
import google.generativeai as genai
import os
import sys

class MyArtificialIntelligenceApp(tk.Tk):
    def init(self):
        super().init()
        self.title("Cosmos AI")
        self.geometry("600x700")
        self.resizable(False, False)
        self.configure(bg="#0A0A2A")
        self.bind("<Escape>", lambda _: self.destroy())

        # Create gradient background
        self.create_gradient_canvas()

        self.Configure ttk style
        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.style.configure(
            "Cosmic.TButton",
            font=("Orbitron", 12, "bold"),
            background="#FF4500",
            foreground="#FFFFFF",
            padding=10,
            borderwidth=0,
        )
        self.style.map(
            "Cosmic.TButton",
            background=[("active", "#FF6347")],
            foreground=[("active", "#FFFFFF")]
        )

        self.create_entries()

    def create_gradient_canvas(self):
        # Create a canvas for the gradient background
        self.canvas = tk.Canvas(self, width=600, height=700, highlightthickness=0)
        self.canvas.place(x=0, y=0)
        # Draw gradient (simplified for Tkinter)
        colors = ["#0A0A2A", "#1C2526", "#2F4F4F"]
        for i in range(700):
            color = colors[i // 234] if i < 700 else colors[-1]
            self.canvas.create_line(0, i, 600, i, fill=color)
        # Add subtle star-like dots
        for _ in range(50):
            x, y = self.random_coord(600, 700)
            self.canvas.create_oval(x, y, x+2, y+2, fill="white", outline="white")

    def random_coord(self, max_x, max_y):
        from random import randint
        return randint(10, max_x-10), randint(10, max_y-10)

    def create_entries(self):
        # Chat display area
        self.entr2 = tk.Text(
            self,
            width=50,
            height=20,
            font=("Orbitron", 12),
            bg="#1C2526",
            fg="#E6E6FA",
            bd=0,
            relief="flat",
            wrap="word",
            insertbackground="white",
            highlightthickness=2,
            highlightbackground="#FF4500",
            highlightcolor="#FF4500"
        )
        self.entr2.place(x=50, y=50)

        # Input area
        self.entr1 = tk.Text(
            self,
            width=40,
            height=2,
            font=("Orbitron", 14),
            bg="#1C2526",
            fg="#E6E6FA",
            bd=0,
            relief="flat",
            insertbackground="white",
            highlightthickness=2,
            highlightbackground="#FF4500",
            highlightcolor="#FF4500"
        )
        self.entr1.place(x=50, y=550)

        # Send button with rounded effect
        send_btn = ttk.Button(
            self,
            text="Send 🚀",
            style="Cosmic.TButton",
            command=self.send_message,
        )
        send_btn.place(x=450, y=560)
        self.entr1.bind("<Return>", lambda _: self.send_message())

        # Clear buttons
        def clear_1():
            self.entr1.delete("1.0", tk.END)

        def clear_2():
            self.entr2.delete("1.0", tk.END)

        clear_btn1 = tk.Button(
            self,
            text="Clear Chat",
            font=("Orbitron", 12, "bold"),
            bg="#4B0082",
            fg="white",
            activebackground="#6A0DAD",
            relief="flat",
            bd=0,
            cursor="hand2",
            command=clear_2
        )
        clear_btn1.place(x=50, y=500)

        clear_btn2 = tk.Button(
            self,
            text="Clear Input",
            font=("Orbitron", 12, "bold"),
            bg="#4B0082",
            fg="white",
            activebackground="#6A0DAD",
            relief="flat",
            bd=0,
            cursor="hand2",
            command=clear_1
        )
        clear_btn2.place(x=450, y=500)

        # Hover effects for buttons
        for btn in [clear_btn1, clear_btn2]:
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg="#6A0DAD"))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg="#4B0082"))



        def send_message(self):
            sms = self.entr1.get('1.0', tk.END).strip()
            if not sms:
                messagebox.showwarning("Input Error", "Please enter a message.")
            return

        try:
            genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
            model = genai.GenerativeModel("gemini-1.5-flash")
            response = model.generate_content(sms)
            answer = response.text
        except Exception as e:
            messagebox.showerror("API Error", f"Failed to get response: {str(e)}")
            return

        self.entr2.insert("1.0", "\n" + "-"*80 + "\n")
        self.entr2.insert("1.0", answer + "\n")
        self.entr1.delete("1.0", tk.END)

if name == "main":
    try:
        ai = MyArtificialIntelligenceApp()
        ai.mainloop()
    except Exception as e:
        print(f"Application failed to start: {e}")
        sys.exit(1)
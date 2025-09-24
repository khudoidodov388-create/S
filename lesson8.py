from tkinter import * 
from tkinter import ttk
import google.generativeai as genai 

class MyAIApp(Tk): 
    def __init__(self): 
        super().__init__() 
        self.title('Pyra') 
        self.geometry('600x700') 
        self.resizable(False, False) 
        self.configure(bg='#1A1A3D')
        self.bind('<Escape>', lambda _: self.destroy())

        self.style = ttk.Style() 
        self.style.theme_use('clam') 
        self.style.configure( 
            'Cosmic.TButton', 
            font=('Montserrat', 12, 'bold'),
            background='#FF4D4D',
            foreground='#FFFFFF', 
            padding=8,
            borderwidth=0,
            relief='flat'
        ) 

        self.style.map( 
            'Cosmic.TButton', 
            background=[('active', '#FF6666')],
            foreground=[('active', '#FFFFFF')] 
        ) 

        self.create_entries() 

    def create_entries(self): 
        self.entr2 = Text( 
            self, 
            width=60, 
            height=18, 
            font=('Roboto Mono', 12),
            bg='#2D2D5A',
            fg='#E6E6FA',
            bd=0, 
            relief='flat', 
            wrap='word', 
            insertbackground='#FF4D4D',
            selectbackground='#FF4D4D',
            selectforeground='#FFFFFF', 
            spacing1=5,
            spacing2=5, 
            spacing3=5 
        ) 
        self.entr2.place(x=25, y=20) 

        self.entr1 = Text( 
            self, 
            width=49, 
            height=2, 
            font=('Montserrat', 14, 'bold'),
            bg='#2D2D5A', 
            fg='#E6E6FA', 
            bd=0, 
            relief='flat', 
            wrap='word', 
            insertbackground='#FF4D4D', 
            selectbackground='#FF4D4D', 
            selectforeground='#FFFFFF' 
        ) 
        self.entr1.place(x=25, y=620) 

        send_btn = ttk.Button( 
            self,
            text='Send', 
            style='Cosmic.TButton', 
            command=self.send_message 
        ) 
        send_btn.place(x=430, y=625) 
        self.entr1.bind('<Return>', lambda _: self.send_message()) 

        def clear_1(): 
            self.entr1.delete('1.0', END) 

        def clear_2(): 
            self.entr2.delete('1.0', END) 

        clear_btn1 = Button( 
            self, 
            text='Clear Chat', 
            font=('Montserrat', 12, 'bold'),
            width=12, 
            height=2, 
            bg='#4A7043',
            fg='#FFFFFF', 
            activebackground='#66A366',
            relief='flat', 
            bd=0, 
            cursor='hand2', 
            command=clear_2 
        ) 
        clear_btn1.place(x=25, y=560) 

        clear_btn2 = Button( 
            self, 
            text='Clear Input', 
            font=('Montserrat', 12, 'bold'), 
            width=12, 
            height=2, 
            bg='#4A7043', 
            fg='#FFFFFF', 
            activebackground='#66A366', 
            relief='flat', 
            bd=0, 
            cursor='hand2', 
            command=clear_1 
        ) 
        clear_btn2.place(x=440, y=535) 

    def send_message(self): 
        sms = self.entr1.get('1.0', END).strip() 
        if not sms: 
            return 

        genai.configure(api_key='AIzaSyDY2fTdtwQFJ4QJphIgrzx9t61hEZLwIC8') 
        model = genai.GenerativeModel('gemini-1.5-flash') 
        responce = model.generate_content(sms) 
        answer = responce.text 

        self.entr2.insert('1.0', '\n' + '-'*107 + '\n') 
        self.entr2.insert('1.0', answer + '\n') 
        self.entr1.delete('1.0', END) 

if __name__ == '__main__': 
    ai = MyAIApp() 
    ai.mainloop()






import tkinter as tk
from tkinter import ttk, messagebox
from googletrans import Translator

translator = Translator()

LANGUAGES = {
    'af': 'Afrikaans',
    'sq': 'Albanian',
    'am': 'Amharic',
    'ar': 'Arabic',
    'hy': 'Armenian',
    'az': 'Azerbaijani',
    'eu': 'Basque',
    'be': 'Belarusian',
    'bn': 'Bengali',
    'bs': 'Bosnian',
    'bg': 'Bulgarian',
    'ca': 'Catalan',
    'ceb': 'Cebuano',
    'zh-cn': 'Chinese (Simplified)',
    'zh-tw': 'Chinese (Traditional)',
    'co': 'Corsican',
    'hr': 'Croatian',
    'cs': 'Czech',
    'da': 'Danish',
    'nl': 'Dutch',
    'en': 'English',
    'eo': 'Esperanto',
    'et': 'Estonian',
    'fi': 'Finnish',
    'fr': 'French',
    'fy': 'Frisian',
    'gl': 'Galician',
    'ka': 'Georgian',
    'de': 'German',
    'el': 'Greek',
    'gu': 'Gujarati',
    'ht': 'Haitian Creole',
    'ha': 'Hausa',
    'haw': 'Hawaiian',
    'he': 'Hebrew',
    'hi': 'Hindi',
    'hmn': 'Hmong',
    'hu': 'Hungarian',
    'is': 'Icelandic',
    'ig': 'Igbo',
    'id': 'Indonesian',
    'ga': 'Irish',
    'it': 'Italian',
    'ja': 'Japanese',
    'jw': 'Javanese',
    'kn': 'Kannada',
    'kk': 'Kazakh',
    'km': 'Khmer',
    'ko': 'Korean',
    'ku': 'Kurdish',
    'ky': 'Kyrgyz',
    'lo': 'Lao',
    'la': 'Latin',
    'lv': 'Latvian',
    'lt': 'Lithuanian',
    'lb': 'Luxembourgish',
    'mk': 'Macedonian',
    'mg': 'Malagasy',
    'ms': 'Malay',
    'ml': 'Malayalam',
    'mt': 'Maltese',
    'mi': 'Maori',
    'mr': 'Marathi',
    'mn': 'Mongolian',
    'my': 'Myanmar (Burmese)',
    'ne': 'Nepali',
    'no': 'Norwegian',
    'ny': 'Chichewa',
    'ps': 'Pashto',
    'fa': 'Persian',
    'pl': 'Polish',
    'pt': 'Portuguese',
    'pa': 'Punjabi',
    'ro': 'Romanian',
    'ru': 'Russian',
    'sm': 'Samoan',
    'gd': 'Scots Gaelic',
    'sr': 'Serbian',
    'st': 'Sesotho',
    'sn': 'Shona',
    'sd': 'Sindhi',
    'si': 'Sinhala',
    'sk': 'Slovak',
    'sl': 'Slovenian',
    'so': 'Somali',
    'es': 'Spanish',
    'su': 'Sundanese',
    'sw': 'Swahili',
    'sv': 'Swedish',
    'tl': 'Tagalog',
    'tg': 'Tajik',
    'ta': 'Tamil',
    'te': 'Telugu',
    'th': 'Thai',
    'tr': 'Turkish',
    'uk': 'Ukrainian',
    'ur': 'Urdu',
    'uz': 'Uzbek',
    'vi': 'Vietnamese',
    'cy': 'Welsh',
    'xh': 'Xhosa',
    'yi': 'Yiddish',
    'yo': 'Yoruba',
    'zu': 'Zulu'
}

class LanguageSelector:
    def __init__(self, master, label_text):
        self.frame = tk.Frame(master)
        self.label = tk.Label(self.frame, text=label_text)
        self.label.pack(side=tk.LEFT, padx=5)
        self.combo = ttk.Combobox(self.frame, values=list(LANGUAGES.values()), state='readonly')
        self.combo.current(21)
        self.combo.pack(side=tk.LEFT, padx=5)
        self.language_code = list(LANGUAGES.keys())[21]
        self.combo.bind("<<ComboboxSelected>>", self.update_language_code)

    def update_language_code(self, event):
        selected_lang = self.combo.get()
        index = list(LANGUAGES.values()).index(selected_lang)
        self.language_code = list(LANGUAGES.keys())[index]

    def get_code(self):
        return self.language_code

class CreateWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Your history words")
        self.geometry('300x800')
        self.config(bg='gray')
        self.protocol("WM_DELETE_WINDOW", self.destroy)

        self.history = []

        self.style = ttk.Style(self)
        self.style.theme_use('clam')
        self.style.configure('Treeview', background='#E5E5E5', foreground='black', font=('Arial', 11, 'bold'))
        self.style.configure('Treeview.Heading', background='#6E6E6E', foreground='white', font=('Arial', 13, 'bold'))

        self.table = ttk.Treeview(self, columns=('Word 1', 'Word 2'), show='headings')
        self.table.heading('Word 1', text='Word 1')
        self.table.heading('Word 2', text='Word 2')
        self.table.column('Word 1', width=150, anchor='center')
        self.table.column('Word 2', width=150, anchor='center')
        self.table.pack(fill=tk.BOTH, expand=True)

        self.scrollbar = ttk.Scrollbar(self, orient='vertical', command=self.table.yview)
        self.table.configure(yscroll=self.scrollbar.set)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        lang_frame = tk.Frame(self, bg='gray')
        lang_frame.pack(pady=10)

        self.world1_selector = LanguageSelector(lang_frame, "World 1")
        self.world1_selector.frame.pack(side=tk.LEFT, padx=10)

        self.world2_selector = LanguageSelector(lang_frame, "World 2")
        self.world2_selector.frame.pack(side=tk.LEFT, padx=10)

        button_frame = tk.Frame(self, bg='gray')
        button_frame.pack(pady=10)

        self.btn_clear = tk.Button(button_frame, text='Clear', command=self.clear_table, bg='#FF0000', fg='white', font=('Arial', 14, 'bold'))
        self.btn_clear.pack(side=tk.LEFT, padx=5)

        self.btn_show_history = tk.Button(button_frame, text='Show History', command=self.show_history, bg='#007BFF', fg='white', font=('Arial', 14, 'bold'))
        self.btn_show_history.pack(side=tk.LEFT, padx=5)

        self.btn_close = tk.Button(button_frame, text='Close', command=self.destroy, bg='#FF0000', fg='white', font=('Arial', 14, 'bold'))
        self.btn_close.pack(side=tk.LEFT, padx=5)

        self.entry1 = tk.Entry(self, width=40, font=('Arial', 14))
        self.entry1.pack(pady=5)
        self.entry2 = tk.Entry(self, width=40, font=('Arial', 14))
        self.entry2.pack(pady=5)

        self.btn_translate = tk.Button(self, text='Translate', command=self.translate_text, font=('Arial', 14, 'bold'))
        self.btn_translate.pack(pady=10)

        self.create_widgets()

    def create_widgets(self):
        pass

    def get_world1_lang(self):
        return self.world1_selector.get_code()

    def get_world2_lang(self):
        return self.world2_selector.get_code()

    def clear_table(self):
        self.table.delete(*self.table.get_children())

    def show_history(self):
        hist_window = tk.Toplevel(self)
        hist_window.title("History")
        hist_window.geometry('500x400')
        hist_window.config(bg='white')

        hist_tree = ttk.Treeview(hist_window, columns=('Word 1', 'Word 2'), show='headings')
        hist_tree.heading('Word 1', text='Word 1')
        hist_tree.heading('Word 2', text='Word 2')
        hist_tree.column('Word 1', width=150, anchor='center')
        hist_tree.column('Word 2', width=150, anchor='center')
        hist_tree.pack(fill=tk.BOTH, expand=True)

        for item in self.history:
            hist_tree.insert('', 'end', values=item)

    def translate_text(self):
        text = self.entry1.get()
        if text:
            src_lang = 'auto'
            dest_lang = self.get_world2_lang()
            try:
                result = translator.translate(text, src=src_lang, dest=dest_lang)
                self.entry2.delete(0, tk.END)
                self.entry2.insert(0, result.text)
                self.history.append((text, result.text))
            except Exception as e:
                messagebox.showerror("Error", str(e))

if __name__ == "__main__":
    app = CreateWindow()
    app.mainloop()
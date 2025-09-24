from datetime import *
import win32com.client 
import tkinter as tk
import time as tm
import keyboard
import sys
import os


class MyClockApp(tk.Tk):
    def init(self):
        super().init()
        self.attributes('-fullscreen', True)
        self.configure(bg='#000000')
        self.create_canva()
        self.bind("<Escape>", self.quit_block)
        self.update_clock() 

    def quit_block(self, event=None):
        os.system("rundll32.exe user32.dll,LockWorkStation")
        self.destroy()

    def create_canva(self):
        self.can1 = tk.Canvas(self, bg = 'Black', highlightthickness=0)
        self.can1.pack(fill=tk.BOTH, expand=True)
    
    def update_clock(self):
        self.can1.delete('all')
        times = tm.strftime('%H:%M:%S')
        dates = datetime.now().strftime('%d - %B - %A')
        width = self.winfo_width()
        heght = self.winfo_height()
        self.can1.create_text(
            width // 2,
            heght // 2 - 250,
            text = 'Gafurov Kabir',
            font=("Algerian", 50, "bold"),
            fill="#DCF11B"
        )
        self.can1.create_text(
            width // 2,
            heght // 2 - 100,
            text = times,
            font=("Segoe UI", 150, "bold"),
            fill="#FFFFFF"
        )
        self.can1.create_text(
            width // 2,
            heght // 2 + 100,
            text = dates,
            font=("Segoe UI", 50, "bold"),
            fill="#18CA98"
        )
        self.after(1000, self.update_clock)
        



def wait_keys_held(keys, hold_time):
    start_time = None
    while True:
        if all(keyboard.is_pressed(k) for k in keys):
            if start_time is None:
                start_time = tm.time()
            elif tm.time() - start_time >= hold_time:
                return True
        else:
            start_time = None
        tm.sleep(0.01)


def install_startup():
    try:
        path = sys.executable if getattr(sys, "frozen", False) else sys.argv[0]
        startup_dir = os.path.join(os.environ["APPDATA"], r"Microsoft\Windows\Start Menu\Programs\Startup")
        shortcut_path = os.path.join(startup_dir, "KabirClock.lnk")
        shell = win32com.client.Dispatch("WScript.Shell")
        shortcut = shell.CreateShortcut(shortcut_path)
        shortcut.TargetPath = path
        shortcut.WorkingDirectory = os.path.dirname(path)
        shortcut.IconLocation = path
        shortcut.save()
        print("✅ Автозапуск насб шуд!")
    except Exception as e:
        print("❌ Хато ҳангоми насб:")

if name == "main":
    if "--install" in sys.argv:
        install_startup()
        sys.exit(0)

    while True:
        if wait_keys_held(['1', '2', '3'], 3):
            my_clock = MyClockApp()
            my_clock.mainloop()
            tm.sleep(0.2)
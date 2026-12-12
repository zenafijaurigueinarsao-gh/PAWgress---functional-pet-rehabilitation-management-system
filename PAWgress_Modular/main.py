import tkinter as tk; from tkinter import ttk, messagebox; from features.theme import BG, NAVY, CORAL, MINT, SAND, WHITE; import sqlite3; from database.database import Database
class App:
    from features.common import card, form
    from features.accounts.view import edit_owner, render_profile
    from features.pets.view import pet, edit_pet, select, remove
    from features.records.view import add_note, notes
    from features.notifications.view import alerts
    from features.home.view import render_home
    from features.therapy.view import toggle, render_therapy
    from features.progress.view import render_progress
    from features.appointments.view import render_appointments
    from features.dashboard.view import show, build_dashboard
    from features.authentication.view import auth, logout
    def __init__(self, db=None):
        self.db = db or Database(); self.accounts = self.db.load(); self.page = "Home"
        self.data = {'owner':'','email':'','pets':[],'active':0}
        self.root = tk.Tk(); self.root.title('PAWgress | Pet Rehabilitation'); self.root.geometry(f"{min(1360,self.root.winfo_screenwidth()-40)}x{min(820,self.root.winfo_screenheight()-85)}"); self.root.minsize(410,480); self.root.configure(bg=BG)
        try: self.root.state('zoomed')
        except tk.TclError: pass
        self.build_dashboard()
        self.root.bind('<MouseWheel>',lambda e:self.canvas.yview_scroll(-int(e.delta/120),'units') if self.app.winfo_ismapped() else self.login_screen.scroll.yview_scroll(-int(e.delta/120),'units')); self.auth()
    def save(self, target=None):
        try: self.db.save(self.accounts)
        except (OSError, sqlite3.Error) as e: messagebox.showerror('Save failed',f'Changes remain in memory only. {e}')
        self.show(target or self.page)
if __name__ == "__main__": App().root.mainloop()

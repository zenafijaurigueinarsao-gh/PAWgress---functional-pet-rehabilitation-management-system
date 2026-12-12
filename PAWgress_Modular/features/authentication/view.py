import tkinter as tk; from tkinter import ttk, messagebox; from features.theme import BG, NAVY, CORAL, MINT, SAND, WHITE; import hashlib, secrets, hmac, sqlite3
def digest(password,salt): return hashlib.pbkdf2_hmac('sha256',password.encode(),bytes.fromhex(salt),600000).hex()
def logout(self):
    self.data={'owner':'','email':'','pets':[],'active':0}; self.app.pack_forget(); self.auth()
def auth(self, create=False):
    self.login_screen.pack(fill='both',expand=True)
    for w in self.login_screen.winfo_children(): w.destroy()
    c=tk.Canvas(self.login_screen,bg=BG,highlightthickness=0); sb=ttk.Scrollbar(self.login_screen,command=c.yview); sb.pack(side='right',fill='y'); c.pack(fill='both',expand=True); c.configure(yscrollcommand=sb.set)
    f=tk.Frame(c,bg=WHITE,padx=36,pady=25); win=c.create_window(0,0,window=f,anchor='n')
    def fit(e=None):
        w,h=c.winfo_width(),c.winfo_height(); c.itemconfigure(win,width=min(460,max(340,w-24))); c.coords(win,w/2,max(12,(h-f.winfo_reqheight())/2)); c.configure(scrollregion=(0,0,w,max(h,f.winfo_reqheight()+24)))
    c.bind('<Configure>',fit); f.bind('<Configure>',fit)
    logo=tk.Frame(f,bg=WHITE); logo.pack(pady=(0,8)); tk.Label(logo,text='🐾 PAW',bg=WHITE,fg=NAVY,font=('Segoe UI',25,'bold')).pack(side='left'); tk.Label(logo,text='gress',bg=WHITE,fg=CORAL,font=('Segoe UI',25,'bold')).pack(side='left')
    tk.Label(f,text='Create Pet Owner Account' if create else 'Pet Owner Sign In',bg=WHITE,fg=NAVY,font=('Segoe UI',12),anchor='w').pack(fill='x',pady=(0,15)); values={}
    for name in (['Full Name','Email Address','Password','Confirm Password'] if create else ['Email Address','Password']):
        tk.Label(f,text=name,bg=WHITE,fg=NAVY,font=('Segoe UI',11),anchor='w').pack(fill='x',pady=(6,4)); v=tk.StringVar(); values[name]=v; e=tk.Entry(f,textvariable=v,show='•' if 'Password' in name else '',font=('Segoe UI',12),bg=BG,fg=NAVY,insertbackground=NAVY,relief='solid',bd=1); e.pack(fill='x',ipady=8,pady=(0,8))
    def submit():
        email=values['Email Address'].get().strip().lower(); pw=values['Password'].get(); record=self.accounts.get(email)
        if create:
            owner=values['Full Name'].get().strip()
            if not owner or '@' not in email or '.' not in email.split('@')[-1] or len(pw)<8 or pw!=values['Confirm Password'].get(): return messagebox.showwarning('Check details','Enter a name, valid email, and matching passwords of at least 8 characters.')
            if record: return messagebox.showwarning('Account exists','Please sign in instead.')
            salt=secrets.token_hex(16); self.accounts[email]=dict(salt=salt,password=digest(pw,salt),data=dict(owner=owner,email=email,pets=[],active=0))
            try: self.db.save(self.accounts)
            except (OSError, sqlite3.Error) as err: self.accounts.pop(email); return messagebox.showerror('Save failed',str(err))
            messagebox.showinfo('Account created','You can now sign in.'); return self.auth()
        if not record or not hmac.compare_digest(record['password'],digest(pw,record['salt'])): return messagebox.showerror('Sign in failed','Incorrect email or password.')
        self.data=record['data']; self.login_screen.pack_forget(); self.app.pack(fill='both',expand=True); self.show('Home')
    tk.Button(f,text='Create Account' if create else 'Sign In',command=submit,bg=NAVY,fg=WHITE,relief='flat',font=('Segoe UI',12,'bold'),pady=10,cursor='hand2').pack(fill='x',pady=(10,10))
    tk.Button(f,text='Already have an account? Sign In' if create else "Don't have an account? Create Account",command=lambda:self.auth(not create),bg=WHITE,fg=NAVY,relief='flat',font=('Segoe UI',10),cursor='hand2').pack(pady=6)
    self.login_screen.scroll=c; f.after_idle(fit)

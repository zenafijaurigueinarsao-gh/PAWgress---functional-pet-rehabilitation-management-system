import tkinter as tk; from tkinter import ttk, messagebox; from features.theme import BG, NAVY, CORAL, MINT, SAND, WHITE
def label(parent, text, size=11, bold=False, color=NAVY):
    tk.Label(parent, text=text, bg=parent['bg'], fg=color, font=('Segoe UI',size,'bold' if bold else 'normal'), anchor='w', justify='left', wraplength=700).pack(fill='x',pady=3)
def button(parent, text, action, bg=NAVY):
    tk.Button(parent,text=text,command=action,bg=bg,fg=WHITE if bg==NAVY else NAVY,relief='flat',font=('Segoe UI',10,'bold'),cursor='hand2',pady=7,wraplength=700).pack(fill='x',pady=4)
def card(self, title, detail='', bg=WHITE):
    f=tk.Frame(self.body,bg=bg,padx=14,pady=10); f.pack(fill='x',pady=5); label(f,title,14,True,WHITE if bg==NAVY else NAVY)
    if detail: label(f,detail,color='#DCE6EA' if bg==NAVY else '#596D74')
    return f
def bar(parent, value):
    t=tk.Frame(parent,bg='#D5E1DB',height=9); t.pack(fill='x',pady=7); t.pack_propagate(False)
    if value: tk.Frame(t,bg=CORAL).place(relwidth=value/100,relheight=1)
def form(self, title, fields, action):
    w=tk.Toplevel(self.root); w.title(title); w.configure(bg=BG); w.geometry(f'520x{min(680,w.winfo_screenheight()-85)}'); w.transient(self.root); w.grab_set(); f=tk.Frame(w,bg=BG,padx=20,pady=12); f.pack(fill='both',expand=True); label(f,title,20,True); values={}
    for name, initial in fields:
        if name == 'Age (years)': label(f,'Age',11,True); age_row=tk.Frame(f,bg=BG); age_row.pack(fill='x'); age_row.columnconfigure((0,1),weight=1,uniform='age')
        parent=tk.Frame(age_row,bg=BG) if name in ('Age (years)','Age (months)') else f
        if parent is not f: parent.grid(row=0,column=int(name=='Age (months)'),sticky='new',padx=(0,5) if name=='Age (years)' else (5,0))
        label(parent,{'Age (years)':'Years','Age (months)':'Months'}.get(name,name),11,parent is f); v=tk.StringVar(w,value=initial[0] if isinstance(initial,tuple) else initial); values[name]=v
        widget=ttk.Combobox(parent,textvariable=v,values=initial[1],state='readonly',font=('Segoe UI',13)) if isinstance(initial,tuple) else tk.Entry(parent,textvariable=v,font=('Segoe UI',13),bg=WHITE,fg=NAVY,relief='flat',highlightthickness=1,highlightbackground='#CBD7D2',highlightcolor=NAVY,insertbackground=NAVY); widget.pack(fill='x',pady=(1,4),ipady=7)
    def submit():
        try: action({k:v.get().strip() for k,v in values.items()})
        except ValueError as e: messagebox.showwarning('Check details',str(e),parent=w); return
        w.destroy()
    button(f,'Save',submit); button(f,'Cancel',w.destroy,MINT)
def required(v):
    if not v: raise ValueError('Please complete all required fields.')
    return v

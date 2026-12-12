from datetime import datetime; from tkinter import messagebox
def alerts(self):
    p=self.pet(); lines=[]
    if p:
        lines=[a['when'].replace('T',' ')+' • '+a['name'] for a in p['appointments'] if a['when']>=datetime.now().isoformat(timespec='minutes')]
        if any(not t['done'] for t in p['tasks']): lines.append('Therapy activities pending.')
    messagebox.showinfo('Reminders','\n'.join(lines) or 'No pending reminders.')

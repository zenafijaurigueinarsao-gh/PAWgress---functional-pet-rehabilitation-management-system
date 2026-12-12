from features.theme import NAVY, MINT, WHITE, CORAL, SAND; from features.common import label, button, bar, required; import tkinter as tk
def render_progress(self, p, tasks, done, percent):
    bar(self.card(f'Therapy completion: {percent}%',f'{done} of {len(tasks)} activities. Not a clinical recovery score.',MINT),percent)
    label(self.body,'Wellness history',16,True)
    if not p['logs']: self.card('No wellness records yet','Existing wellness records will appear here when available.')
    else:
        history=sorted(p['logs'].items())[-7:]; g=tk.Canvas(self.card('Energy trend','Last 7 recorded days'),height=120,bg=WHITE,highlightthickness=0); g.pack(fill='x')
        def draw(e):
            g.delete('all'); pts=[(30+i*(e.width-60)/max(1,len(history)-1),85-int(v['Energy'])*6) for i,(_,v) in enumerate(history)]
            if len(pts)>1: g.create_line(*[n for point in pts for n in point],fill=NAVY,width=3)
            for (x,y),(day,v) in zip(pts,history): g.create_oval(x-4,y-4,x+4,y+4,fill=CORAL,outline=NAVY); g.create_text(x,y-12,text=v['Energy'],fill=NAVY); g.create_text(x,105,text=day[5:],fill=NAVY)
        g.bind('<Configure>',draw)
        for day,v in sorted(p['logs'].items(),reverse=True):
            f=self.card(day,v['Mood']+' · '+v['Mobility']+'\n'+v['Notes']); label(f,'Energy: '+v['Energy']+'/10'); bar(f,int(v['Energy'])*10); label(f,'Appetite: '+v['Appetite']+'/10'); bar(f,int(v['Appetite'])*10)
    button(self.body,'View care notes',self.notes,MINT)

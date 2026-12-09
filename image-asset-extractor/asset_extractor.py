import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageTk

def prepare(path, mode='auto', threshold=100):
    a=np.array(Image.open(path).convert('RGBA'))
    rgb=a[:,:,:3].astype(np.int16); alpha=a[:,:,3]
    if mode=='auto': mode='alpha' if np.mean(alpha<32)>.08 else 'white'
    if mode=='white':
        # Neutral light background and gray grid lines; preserve colored objects.
        spread=rgb.max(2)-rgb.min(2)
        mask=(spread>max(12,threshold//4)) | (rgb.min(2)<100)
        alpha=np.where(mask,alpha,0).astype(np.uint8)
    core=(alpha>=threshold).astype(np.uint8)
    n,labels,stats,_=cv2.connectedComponentsWithStats(core,8)
    keep=np.zeros(n,np.uint8); keep[1:]=(stats[1:,4]>=30)
    core=keep[labels]
    edge=cv2.dilate(core,np.ones((3,3),np.uint8))
    a[:,:,3]=np.where(edge,alpha,0)
    return Image.fromarray(a)

def detect(im, minimum=600, gap=5):
    m=(np.array(im)[:,:,3]>100).astype(np.uint8)
    if gap: m=cv2.dilate(m,np.ones((gap*2+1,gap*2+1),np.uint8))
    n,_,stats,_=cv2.connectedComponentsWithStats(m,8)
    boxes=[]
    for x,y,w,h,area in stats[1:]:
        if area>=minimum and w>12 and h>12: boxes.append((max(0,int(x)),max(0,int(y)),min(im.width,int(x+w)),min(im.height,int(y+h))))
    return sorted(boxes,key=lambda b:(round((b[1]+b[3])/2/80),b[0]))

def export(im,boxes,out,prefix,padding=4):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    count=0
    for i,b in enumerate(boxes,1):
        crop=im.crop(b); bb=crop.getchannel('A').getbbox()
        if not bb: continue
        crop=crop.crop(bb); result=Image.new('RGBA',(crop.width+2*padding,crop.height+2*padding));result.paste(crop,(padding,padding));result.save(out/f'{prefix}_{i:03}.png');count+=1
    return count

class App:
    def __init__(self,r):
        self.r=r; r.title('Asset Extractor');r.geometry('1200x850');self.path=None;self.boxes=[];self.im=None;self.start=None
        bar=ttk.Frame(r);bar.pack(fill='x');self.mode=tk.StringVar(value='auto');self.threshold=tk.IntVar(value=100);self.gap=tk.IntVar(value=5);self.minimum=tk.IntVar(value=600)
        ttk.Button(bar,text='Otwórz grafikę',command=self.open).pack(side='left');ttk.Combobox(bar,textvariable=self.mode,values=['auto','alpha','white'],width=8,state='readonly').pack(side='left')
        for name,var in [('Próg',self.threshold),('Łączenie px',self.gap),('Min. obszar',self.minimum)]:
            ttk.Label(bar,text=name).pack(side='left');ttk.Entry(bar,textvariable=var,width=5).pack(side='left')
        ttk.Button(bar,text='Wykryj ponownie',command=self.scan).pack(side='left');ttk.Button(bar,text='Eksport PNG',command=self.save).pack(side='right')
        self.status=ttk.Label(r,text='LPM: dodaj prostokąt | PPM: usuń prostokąt | Wykryj ponownie: reset');self.status.pack(fill='x')
        self.canvas=tk.Canvas(r,bg='#777777');self.canvas.pack(fill='both',expand=True);self.canvas.bind('<Configure>',lambda e:self.draw());self.canvas.bind('<ButtonPress-1>',self.press);self.canvas.bind('<B1-Motion>',self.drag);self.canvas.bind('<ButtonRelease-1>',self.release);self.canvas.bind('<Button-3>',self.remove)
    def open(self):
        p=filedialog.askopenfilename(filetypes=[('Grafiki','*.png *.webp *.jpg *.jpeg *.bmp'),('Wszystkie','*.*')]);
        if p:self.path=p;self.scan()
    def scan(self):
        if not self.path:return
        try:self.im=prepare(self.path,self.mode.get(),max(1,min(255,self.threshold.get())));self.boxes=detect(self.im,max(1,self.minimum.get()),max(0,min(30,self.gap.get())));self.draw()
        except Exception as e:messagebox.showerror('Błąd',str(e))
    def draw(self):
        if self.im is None:return
        c=self.canvas;c.delete('all');self.scale=min(c.winfo_width()/self.im.width,c.winfo_height()/self.im.height);w=max(1,int(self.im.width*self.scale));h=max(1,int(self.im.height*self.scale));self.photo=ImageTk.PhotoImage(self.im.resize((w,h),Image.Resampling.LANCZOS));c.create_image(0,0,image=self.photo,anchor='nw')
        for i,b in enumerate(self.boxes,1):
            q=[v*self.scale for v in b];c.create_rectangle(*q,outline='#00ffff',width=2);c.create_text(q[0]+4,q[1]+4,text=str(i),anchor='nw',fill='white',font=('Arial',12,'bold'))
        self.status.config(text=f'{len(self.boxes)} obiektów | LPM: dodaj prostokąt | PPM: usuń | Wykryj ponownie: reset')
    def press(self,e):self.start=(e.x,e.y)
    def drag(self,e):
        if self.start:self.canvas.delete('draft');self.canvas.create_rectangle(*self.start,e.x,e.y,outline='yellow',tags='draft')
    def release(self,e):
        if self.im is None or not self.start:return
        x,y=self.start;self.start=None;s=self.scale;b=(max(0,int(min(x,e.x)/s)),max(0,int(min(y,e.y)/s)),min(self.im.width,int(max(x,e.x)/s)),min(self.im.height,int(max(y,e.y)/s)))
        if b[2]-b[0]>5 and b[3]-b[1]>5:self.boxes.append(b)
        self.draw()
    def remove(self,e):
        if self.im is None:return
        x,y=e.x/self.scale,e.y/self.scale
        for i in range(len(self.boxes)-1,-1,-1):
            a,b,c,d=self.boxes[i]
            if a<=x<=c and b<=y<=d:self.boxes.pop(i);break
        self.draw()
    def save(self):
        if self.im is None:return
        p=filedialog.askdirectory();
        if p:
            folder=Path(p)/Path(self.path).stem
            if folder.exists() and any(folder.glob('*.png')) and not messagebox.askyesno('Nadpisanie','Folder zawiera PNG. Kontynuować?'):return
            n=export(self.im,self.boxes,folder,'asset');messagebox.showinfo('Eksport',f'Zapisano {n} PNG w {folder}')
if __name__=='__main__':
    root=tk.Tk();App(root);root.mainloop()

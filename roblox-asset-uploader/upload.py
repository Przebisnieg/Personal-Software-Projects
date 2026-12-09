import csv, json, time, hashlib, threading, queue
from pathlib import Path
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import requests

BASE='https://apis.roblox.com/assets/v1/'
root=tk.Tk(); root.title('Roblox Asset Uploader'); root.geometry('760x530')
folder=tk.StringVar(); uid=tk.StringVar(); key=tk.StringVar(); events=queue.Queue()
for label,var,secret in [('Folder grafik',folder,False),('Roblox User ID',uid,False),('API Key',key,True)]:
    ttk.Label(root,text=label).pack(anchor='w',padx=15,pady=(8,0))
    row=ttk.Frame(root); row.pack(fill='x',padx=15)
    ttk.Entry(row,textvariable=var,show='*' if secret else '').pack(side='left',fill='x',expand=True)
    if var is folder: ttk.Button(row,text='Wybierz',command=lambda: folder.set(filedialog.askdirectory())).pack(side='right')
log=tk.Text(root,height=15); log.pack(fill='both',expand=True,padx=15,pady=10)
stop=threading.Event()
def emit(s): events.put(str(s))
def work(directory,user,secret):
    base=Path(directory); out=base/'_roblox_export'; out.mkdir(exist_ok=True)
    statefile=out/'state.json'; state={}
    try:
        if statefile.exists(): state=json.loads(statefile.read_text(encoding='utf-8'))
        def save():
            tmp=statefile.with_suffix('.tmp'); tmp.write_text(json.dumps(state,ensure_ascii=False,indent=2),encoding='utf-8'); tmp.replace(statefile)
            rows=[dict(path=p,asset_id=v['id']) for p,v in state.items() if v.get('id') and v.get('user')==user]
            (out/'assets.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')
            with (out/'assets.csv').open('w',encoding='utf-8-sig',newline='') as f:
                w=csv.DictWriter(f,fieldnames=['path','asset_id']); w.writeheader(); w.writerows(rows)
            def quote(s): return json.dumps(s,ensure_ascii=False)
            (out/'Assets.lua').write_text('return {\n'+''.join('    ['+quote(r['path'])+'] = '+quote('rbxassetid://'+str(r['asset_id']))+',\n' for r in rows)+'}\n',encoding='utf-8')
        files=sorted(p for p in base.rglob('*') if p.is_file() and p.suffix.lower()=='.png' and out not in p.parents)
        emit(f'Znaleziono {len(files)} PNG')
        session=requests.Session(); session.headers['x-api-key']=secret
        for i,p in enumerate(files,1):
            if stop.is_set(): break
            rel=p.relative_to(base).as_posix(); digest=hashlib.sha256(p.read_bytes()).hexdigest(); old=state.get(rel,{})
            if old.get('hash')==digest and old.get('user')==user:
                if old.get('id'): emit(f'{i}/{len(files)} Pomijam {rel}'); continue
                op=old.get('operation')
            else: op=None
            try:
                if not op:
                    name=(p.parent.name+'_'+p.stem)[:50]
                    payload={'assetType':'Image','displayName':name,'description':'Game asset','creationContext':{'creator':{'userId':user}}}
                    with p.open('rb') as f:
                        r=session.post(BASE+'assets',data={'request':json.dumps(payload)},files={'fileContent':(p.name,f,'image/png')},timeout=90)
                    if r.status_code==429: emit('Limit API. Wznow pozniej.'); break
                    r.raise_for_status(); op=r.json()['path']; state[rel]={'hash':digest,'user':user,'operation':op}; save()
                for attempt in range(90):
                    if stop.is_set(): break
                    r=session.get(BASE+op.lstrip('/').removeprefix('assets/v1/'),timeout=30)
                    if r.status_code==429: time.sleep(10); continue
                    r.raise_for_status(); data=r.json()
                    if data.get('done'):
                        if data.get('error'): raise RuntimeError(str(data['error']))
                        asset=data.get('response',{}); aid=asset.get('assetId') or str(asset.get('path','')).split('/')[-1]
                        if not str(aid).isdigit(): raise RuntimeError('Brak ID w odpowiedzi: '+str(asset))
                        state[rel]['id']=str(aid); save(); emit(f'{i}/{len(files)} OK {rel}: {aid}'); break
                    time.sleep(2)
                else: emit('Operacja nadal oczekuje. Wznow program pozniej.'); break
            except Exception as e:
                emit(f'BLAD {rel}: {e}'); emit('Zatrzymano, aby uniknac kolejnych bledow.'); break
            time.sleep(1)
        save(); emit(f'Wyniki: {out}')
    except Exception as e: emit(f'BLAD: {e}')
    finally: events.put(None)
def start():
    if not Path(folder.get()).is_dir() or not folder.get() or not uid.get().strip().isdigit() or not key.get().strip(): messagebox.showerror('Blad','Uzupelnij folder, User ID i API Key'); return
    stop.clear(); go.config(state='disabled'); threading.Thread(target=work,args=(folder.get(),uid.get().strip(),key.get().strip()),daemon=True).start()
def drain():
    while not events.empty():
        s=events.get()
        if s is None: go.config(state='normal')
        else: log.insert('end',s+'\n'); log.see('end')
    root.after(100,drain)
bar=ttk.Frame(root); bar.pack(pady=8); go=ttk.Button(bar,text='Przeslij / wznow',command=start); go.pack(side='left'); ttk.Button(bar,text='Zatrzymaj',command=stop.set).pack(side='left'); drain(); root.mainloop()

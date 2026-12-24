"""Soát giọng đọc: so chữ máy nghe được (sau tm.py chep) với lời kịch bản, và đọc lại riêng những câu sai.
Chạy bằng Python giọng đọc (có vieneu, soundfile, faster_whisper, scipy):
  soat_giong.py <thư mục tập> [số đoạn…]            chỉ liệt kê câu cần nghe lại
  soat_giong.py <thư mục tập> [số đoạn…] --doc-lai 5  đọc mỗi câu đó tối đa 5 lần, giữ bản khớp nhất, ghép lại đoạn (câu khác giữ nguyên)
Máy không nghe như tai người: danh sách này để nhờ người dùng nghe, không phải phán quyết."""
import sys,os,re,json,glob,difflib,unicodedata,subprocess,importlib.util
from pathlib import Path
HERE=Path(__file__).resolve().parent; sys.path.insert(0,str(HERE.parent/'engine')); sys.dont_write_bytecode=True
CHON=Path(os.environ.setdefault('VIENEU_CHON',str(Path.home()/'.cache/hieuai-truyen-ma/giong-chon'))); CHON.mkdir(parents=True,exist_ok=True)
sp=importlib.util.spec_from_file_location('gv',HERE/'giong_vieneu.py'); gv=importlib.util.module_from_spec(sp); sp.loader.exec_module(gv)
TUC={'đéo','địt','lồn','cặc','đụ','đĩ','buồi'}
def tu(s): return re.findall(r'\w+',unicodedata.normalize('NFC',s).lower())
def loi(d):
    sp=importlib.util.spec_from_file_location('doan_'+d.name.replace('-','_'),d/'doan.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m.LOI
def vai_dong(LOI): return {v:[x[1].replace('|',' ') for x in LOI if x[0]==v] for v in dict.fromkeys(x[0] for x in LOI)}
def doc_(s):
    for a,b in getattr(tap,'DOC',{}).items(): s=re.sub(rf'(?<!\w){a}(?!\w)',b,s)
    return s
def soat(d):
    sai=[]; tong=khop=0
    for v,dong in vai_dong(loi(d)).items():
        j=d/'giong'/f'{v}.mp3.chu.json'
        if not j.exists(): continue
        W=json.load(open(j,encoding='utf8'))
        if len(W)>3 and all(q[3]==1.0 for q in W): print(f'  ! {d.name} {v}: chưa dò bằng máy (chạy tm.py chep) hoặc file quá ngắn: nghe tay')
        muon=[]; chu=[]
        for i,s in enumerate(dong):
            for w in tu(s): muon.append(w); chu.append(i)
        nghe=[w for q in W for w in tu(q[0])]; ok=[0]*len(muon); them={}
        for tag,a,b,c,e in difflib.SequenceMatcher(None,muon,nghe,autojunk=False).get_opcodes():
            if tag=='equal':
                for k in range(a,b): ok[k]=1
            elif a<len(muon): them.setdefault(chu[a],[]).extend(nghe[c:e])
        for i,s in enumerate(dong):
            ks=[k for k,c in enumerate(chu) if c==i]; r=sum(ok[k] for k in ks)/max(1,len(ks)); tong+=len(ks); khop+=sum(ok[k] for k in ks)
            tuc=TUC&set(them.get(i,[]))
            if r<.75 or tuc: sai.append(dict(d=d,v=v,s=s,r=r,nghe=' '.join(them.get(i,[])),tuc=bool(tuc)))
    return sai,khop,tong
def tach(d):
    """cắt file giọng đã có thành từng câu (theo quãng lặng 0,7 giây) cất vào kho chọn, để ghép lại chỉ câu đọc lại là đổi"""
    import numpy as np, soundfile as sf
    for v,dong in vai_dong(loi(d)).items():
        cs=[gv.chon(tap.VAI[v]['giong'],doc_(s)) for s in dong]
        if all(c.exists() for c in cs): continue
        f=str(d/'giong'/f'{v}.mp3')
        sr=int(subprocess.run(['ffprobe','-v','error','-show_entries','stream=sample_rate','-of','csv=p=0',f],capture_output=True,text=True).stdout.split()[0])
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
        h=int(.01*sr); e=np.array([np.abs(x[i:i+h]).max() for i in range(0,len(x),h)])
        for nguong,dai in((.002,64),(.004,62),(.001,66),(.006,60),(.003,56),(.008,66)):
            im=e<nguong; lang=[]; i=0
            while i<len(im):
                if im[i]:
                    k=i
                    while k<len(im) and im[k]: k+=1
                    if k-i>=dai: lang.append((i,k))
                    i=k
                else: i+=1
            moc=[0]+[k for a,b in lang for k in(a,b)]+[len(e)]
            khuc=[(moc[k],moc[k+1]) for k in range(0,len(moc),2) if moc[k+1]-moc[k]>8]
            if len(khuc)==len(dong): break
        if len(khuc)!=len(dong): print(f'  KHÔNG TÁCH ĐƯỢC {d.name} {v} ({len(khuc)} khúc / {len(dong)} câu): bỏ qua đoạn này, tránh đổi cả câu đang đúng'); return False
        for (a,b),c in zip(khuc,cs):
            if not c.exists(): sf.write(c,gv.cat_lang(x[a*h:b*h],sr),sr)   # cắt lặng đầu cuối: giọng ghép lại không dài thêm
    return True
def main():
    global tap
    a=sys.argv[1:]; K=0
    if '--doc-lai' in a: i=a.index('--doc-lai'); K=int(a[i+1]); del a[i:i+2]
    if not a: sys.exit(__doc__)
    D=Path(a[0]).resolve()/'3. Dựng'; so=[int(x) for x in a[1:]]
    sys.path.insert(0,str(D)); import tap
    ds=[Path(p) for p in sorted(glob.glob(str(D/'doan-*'))) if not so or int(p[-2:]) in so]
    sai=[]; khop=tong=0
    for d in ds:
        s,k,t=soat(d); sai+=s; khop+=k; tong+=t
    print(f'khớp {100*khop/max(1,tong):.1f}% ; {len(sai)} câu cần nghe lại')
    for q in sai: print(f"  {q['d'].name} {q['v']:8} {q['r']:.2f} {q['s']}   ← {q['nghe']}"+(' [NGHE NHƯ TỤC]' if q['tuc'] else ''))
    if not K or not sai: return
    import numpy as np, soundfile as sf
    from scipy.signal import resample_poly
    from faster_whisper import WhisperModel
    lam=[d for d in dict.fromkeys(q['d'] for q in sai) if tach(d)]
    tts=gv.mo_hinh(); sr=tts.sample_rate; wm=WhisperModel('turbo',device='cpu',compute_type='int8')
    for q in sai:
        if q['d'] not in lam: continue
        g=tap.VAI[q['v']]['giong']; s=doc_(q['s']); muon=tu(q['s']); tot=None
        bien=[s,s,s.replace('!','.'),s,s.replace('!',',').rstrip(',.?')+'.']
        for k in range(K):
            y=gv.cat_lang(np.asarray(tts.infer(text=bien[k%len(bien)],voice=tts.get_preset_voice(g)),dtype=np.float32),sr)
            seg,_=wm.transcribe(resample_poly(y,16000,sr).astype(np.float32),language='vi',condition_on_previous_text=False)
            nghe=tu(' '.join(x.text for x in seg))
            r=difflib.SequenceMatcher(None,muon,nghe,autojunk=False).ratio()-(1 if TUC&set(nghe) else 0)-.02*max(0,len(y)/sr-len(muon)*.55)
            if tot is None or r>tot[0]: tot=(r,y,nghe)
            if r>=.99: break
        sf.write(gv.chon(g,s),tot[1],sr); print(f"  đọc lại {q['d'].name} {q['v']} {q['r']:.2f}→{tot[0]:.2f}: {q['s']} | {' '.join(tot[2])}",flush=True)
    for d in lam:
        subprocess.run([sys.executable,str(HERE/'giong_vieneu.py'),str(d)],check=True)
        subprocess.run([sys.executable,str(HERE/'tm.py'),'chep',str(d)],check=True)
    print('Xong. Đoạn đã đổi giọng cần dựng lại:',', '.join(d.name for d in lam))
if __name__=='__main__': main()

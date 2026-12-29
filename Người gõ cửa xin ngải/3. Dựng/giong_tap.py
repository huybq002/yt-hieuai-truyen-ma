"""Tạo giọng cho tập: mỗi câu đọc tới khi máy nghe lại đúng chữ (tối đa 6 lần), rồi chỉnh nhịp/cao/hiệu ứng theo vai.
Chạy bằng Python giọng đọc: python giong_tap.py doan-01 [doan-02 …]   (bản đọc thô lưu ở VIENEU_CHON, chạy lại không đọc lại)"""
import sys,os,re,json,subprocess,hashlib,difflib,importlib.util
from pathlib import Path
import numpy as np, soundfile as sf
TAP=Path(__file__).resolve().parent; SK=TAP.parent.parent/'.claude/skills/hieuai-truyen-ma'
sys.path[:0]=[str(TAP),str(SK/'engine'),str(SK/'scripts')]
import giong_vieneu as gv, tap
from faster_whisper import WhisperModel
CHON=Path(os.environ.get('VIENEU_CHON',str(Path.home()/'.cache/hieuai-truyen-ma/giong-chon'))); CHON.mkdir(parents=True,exist_ok=True)
tts=gv.mo_hinh(); SR=tts.sample_rate; wm=WhisperModel('turbo',device='cpu',compute_type='int8')
def loc(y,af):
    r=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',af,'-f','f32le','-ar',str(SR),'-ac','1','-'],input=y.astype(np.float32).tobytes(),capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).copy()
def chinh(nua,nhip): return lambda y:loc(y,f'rubberband=pitch={2**(nua/12):.4f}:tempo={nhip}:formant=preserved')
def chuan(y,db=-20):
    r=np.sqrt(np.mean(y[np.abs(y)>.02*np.abs(y).max()]**2)); y=y*10**(db/20)/r; p=np.abs(y).max(); return y*(.89/p) if p>.89 else y
def nhai(nua,nhip): return lambda y:loc(y,f'rubberband=pitch={2**(nua/12):.4f}:tempo={nhip}:formant=preserved,aecho=0.8:0.75:45:0.22')   # giống thật, chỉ vang nhẹ
def con_thu(y):   # con thú: khàn, nghẹn, hai lớp
    a=loc(y,f'rubberband=pitch={2**(-3/12):.4f}:tempo=0.8:formant=preserved'); b=loc(y,f'rubberband=pitch={2**(-10/12):.4f}:tempo=0.8'); n=min(len(a),len(b))
    return loc(chuan(a[:n])+chuan(b[:n],-28),'aecho=0.8:0.7:30:0.25')
def ke_muon(y):   # kẻ trong rừng: rít, khản
    a=loc(y,f'rubberband=pitch={2**(-5/12):.4f}:tempo=0.82'); b=loc(y,f'rubberband=pitch={2**(2/12):.4f}:tempo=0.82:formant=preserved'); n=min(len(a),len(b))
    return loc(chuan(a[:n])+chuan(b[:n],-30),'highpass=f=120,aecho=0.8:0.75:55:0.3')
XU=dict(KE=lambda y:y,SANG=chinh(0,.84),DAC=chinh(0,.86),GIA=chinh(-2.5,.78),THU=con_thu,MUON=ke_muon,TU=chinh(-2,.8),MAN=chinh(0,.82),ME=chinh(-2.5,.8),BONG=chinh(3.5,.9),
        MAN_G=nhai(0,.82),ME_G=nhai(-2.5,.8),BONG_G=nhai(3.5,.9))
chu=lambda s:re.findall(r'\w+',s.lower())
def doc(v,s):
    """đọc nhiều lần, giữ bản mà SAU khi xử lý theo vai máy vẫn nghe đúng chữ nhất → trả tiếng đã xử lý"""
    giong=tap.VAI[v]['giong']; f=CHON/(hashlib.sha1(f'xl|{v}|{giong}|{s}'.encode()).hexdigest()+'.wav')
    if f.exists(): return XU[v](sf.read(f,dtype='float32')[0])
    best=(-1,None,'')
    for k in range(7):
        y=gv.cat_lang(np.asarray(tts.infer(text=s,voice=tts.get_preset_voice(giong)),dtype=np.float32),SR); z=XU[v](y)
        y16=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-f','f32le','-ar','16000','-ac','1','-'],input=z.astype(np.float32).tobytes(),capture_output=True,check=True).stdout,np.float32).copy()
        seg,_=wm.transcribe(y16,language='vi',beam_size=5,condition_on_previous_text=False)
        n=' '.join(x.text for x in seg).strip().replace('19','mười chín'); r=difflib.SequenceMatcher(None,chu(s),chu(n)).ratio()
        if r>best[0]: best=(r,y,n)
        if r>=.999: break
    if best[0]<.999: print(f'  {v}: nghe chưa khớp {best[0]:.2f} | cần: {s} | nghe: {best[2]}')
    sf.write(f,best[1],SR); return XU[v](best[1])
for d in sys.argv[1:]:
    d=Path(d).resolve()
    sys.path.insert(0,str(d))
    sp=importlib.util.spec_from_file_location('doan_'+d.name.replace('-','_'),d/'doan.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); sys.path.pop(0)
    ra=d/'giong'; ra.mkdir(exist_ok=True)
    for f in ra.glob('*'): f.unlink()
    for v in dict.fromkeys(x[0] for x in m.LOI):
        x=[np.zeros(int(.3*SR),np.float32)]; t=.3; W=[]
        for vv,txt,*_ in m.LOI:
            if vv!=v: continue
            s=txt.replace('|',' ')
            for a,b in tap.DOC.items(): s=re.sub(rf'(?<!\w){a}(?!\w)',b,s)
            y=chuan(doc(v,s)).astype(np.float32)
            ws=re.findall(r'\w+',txt.replace('|',' ')); k=np.array([len(w)+1 for w in ws],float); q=np.concatenate([[0],np.cumsum(k)/k.sum()])*len(y)/SR
            W+=[(w,round(t+q[i],3),round(t+q[i+1],3),1.0) for i,w in enumerate(ws)]
            x+=[y,np.zeros(int(.7*SR),np.float32)]; t+=len(y)/SR+.7
        x=np.concatenate(x); f=ra/f'{v}.mp3'; tam=f'/tmp/_vai_{os.getpid()}.wav'; sf.write(tam,x,SR)
        subprocess.run(['ffmpeg','-y','-v','error','-i',tam,'-b:a','192k',str(f)],check=True)
        if len(x)/SR<2.5:   # file quá ngắn: whisper hay bịa chữ → giữ giờ chia đều
            j=str(f)+'.chu.json'; json.dump(W,open(j,'w'),ensure_ascii=False); u=os.path.getmtime(f)+5; os.utime(j,(u,u))
        print(d.name,v,f'{len(x)/SR:.1f}s')

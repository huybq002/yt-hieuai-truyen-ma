"""Tạo giọng VieNeu-TTS (Apache-2.0) cho một đoạn: đọc LOI trong doan.py → giong/<VAI>.mp3 + .chu.json. Sau đó chạy tm.py chep để dò giờ từng chữ.
Cài một lần: python3 -m venv ~/vn && ~/vn/bin/pip install vieneu "tokenizers<0.23"
Chạy: ~/vn/bin/python giong_vieneu.py <thư mục đoạn> [KE="Thiện Minh" …]  (vai có ncc='VieNeu' trong tap.py thì khỏi gõ)
"""
import sys,os,re,json,subprocess,hashlib,importlib.util
from pathlib import Path
import numpy as np, soundfile as sf
GOC=Path(__file__).resolve().parent.parent/'engine'
sys.path.insert(0,str(GOC))
KHO=Path(os.environ.get('VIENEU_DIR',Path.home()/'.cache/vieneu-local'))
def tai():
    from huggingface_hub import snapshot_download
    a=snapshot_download('pnnbao-ump/VieNeu-TTS-v3-Turbo',local_dir=str(KHO/'VieNeu-TTS-v3-Turbo'))
    b=snapshot_download('OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX',local_dir=str(KHO/'MOSS-Audio-Tokenizer-Nano-ONNX')); return a
def mo_hinh():
    a=tai()
    from vieneu import Vieneu
    from vieneu._v3_turbo_engine import onnx_runtime_lite as o
    def _fetch(repo,files,sub):
        b=Path(KHO/('VieNeu-TTS-v3-Turbo' if 'VieNeu' in repo else 'MOSS-Audio-Tokenizer-Nano-ONNX')); return b/sub if sub else b
    o.OnnxV3LiteEngine._fetch=staticmethod(_fetch)
    return Vieneu(backbone_repo=a)
def cat_lang(x,sr,tran=.012):
    e=np.abs(x); ix=np.where(e>tran*max(e.max(),1e-6)*8)[0]
    return x[max(0,ix[0]-int(.03*sr)):ix[-1]+int(.08*sr)] if len(ix) else x
def chon(giong,chu):
    """bản đọc đã chọn riêng cho một câu (biến môi trường VIENEU_CHON = thư mục chứa wav): dùng lại thay vì đọc mới"""
    d=os.environ.get('VIENEU_CHON')
    return Path(d)/(hashlib.sha1(f'{giong}|{chu}'.encode()).hexdigest()+'.wav') if d else None
def main():
    d=Path(sys.argv[1]); giong=dict(a.split('=',1) for a in sys.argv[2:])
    sys.path[:0]=[str(d.resolve()),str(d.resolve().parent)]
    sp=importlib.util.spec_from_file_location('doan',d/'doan.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    ra=d/'giong'; ra.mkdir(exist_ok=True); tts=mo_hinh(); sr=tts.sample_rate
    try: import tap; DOC=getattr(tap,'DOC',{})   # DOC trong tap.py: chữ giọng đọc sai → cách viết để đọc đúng (phụ đề giữ chữ gốc)
    except ImportError: tap=None; DOC={}
    for k,c in getattr(tap,'VAI',{}).items():   # vai đã khai giọng VieNeu trong tap.py thì không cần gõ lại
        if c.get('ncc')=='VieNeu': giong.setdefault(k,c['giong'])
    def doc_(s):
        for a,b in DOC.items(): s=re.sub(rf'(?<!\w){a}(?!\w)',b,s)
        return s
    for v in dict.fromkeys(x[0] for x in m.LOI):
        if v not in giong: sys.exit(f'Chưa chọn giọng cho vai {v}: thêm {v}="Tên giọng" (xem tts.list_preset_voices())')
        x=[np.zeros(int(.3*sr))]; t=.3; W=[]
        for vv,txt,*_ in m.LOI:
            if vv!=v: continue
            s=txt.replace('|',' '); c=chon(giong[v],doc_(s))
            y=sf.read(c,dtype='float32')[0] if c and c.exists() else cat_lang(np.asarray(tts.infer(text=doc_(s),voice=tts.get_preset_voice(giong[v])),dtype=np.float32),sr)
            ws=re.findall(r'\w+',s,re.U); k=np.array([len(w)+1 for w in ws],float); q=np.concatenate([[0],np.cumsum(k)/k.sum()])*len(y)/sr
            W+=[(w,round(t+q[i],3),round(t+q[i+1],3),1.0) for i,w in enumerate(ws)]
            x+=[y,np.zeros(int(.7*sr))]; t+=len(y)/sr+.7
        f=ra/f'{v}.mp3'; w_=str(f)+'.wav'; sf.write(w_,np.concatenate(x),sr); subprocess.run(['ffmpeg','-y','-v','error','-i',w_,str(f)],check=True); os.remove(w_)
        j=str(f)+'.chu.json'; json.dump(W,open(j,'w'),ensure_ascii=False); u=os.path.getmtime(f)+(5 if sum(map(len,x))/sr<2.5 else -5); os.utime(j,(u,u))   # file quá ngắn: whisper hay bịa chữ → giữ giờ chia đều theo kịch bản   # còn lại: cũ hơn file giọng để `chep` dò lại giờ thật; print(v,giong[v],f'{t:.1f}s',len(W),'chữ')
    k=ra/'KHONG-LOI.txt'
    if k.exists(): k.unlink()
if __name__=='__main__': main()

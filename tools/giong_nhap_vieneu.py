"""Tạo GIỌNG NHÁP miễn phí bằng VieNeu-TTS (chạy trên CPU, không cần mạng sau khi tải mô hình).
Đọc lời trong doan.py của một đoạn → ghi giong-nhap/<VAI>.mp3 + <VAI>.mp3.chu.json (giờ từng chữ, ước theo độ dài chữ).
Dùng thay cho `tm.py nhap` khi máy không có giọng tiếng Việt. KHÔNG phải giọng thật: chỉ để xem truyện/hình/nhịp.

Cài (một lần):  python3 -m venv ~/vn && ~/vn/bin/pip install vieneu "tokenizers<0.23"
Chạy:           ~/vn/bin/python tools/giong_nhap_vieneu.py "Chum trong xó tối/3. Dựng/doan-01" KE="Ngọc Linh" NHUNG="Trúc Ly"
Lần đầu tự tải ~2,2 GB mô hình từ Hugging Face vào ~/.cache/vieneu-local (thư mục thật, không symlink: onnxruntime không đọc được symlink của cache HF)."""
import sys,os,re,json,subprocess,importlib.util
from pathlib import Path
import numpy as np, soundfile as sf
GOC=Path(__file__).resolve().parent.parent/'.claude/skills/hieuai-truyen-ma/engine'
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
def main():
    d=Path(sys.argv[1]); giong=dict(a.split('=',1) for a in sys.argv[2:])
    sp=importlib.util.spec_from_file_location('doan',d/'doan.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    ra=d/'giong-nhap'; ra.mkdir(exist_ok=True); tts=mo_hinh(); sr=tts.sample_rate
    for v in dict.fromkeys(x[0] for x in m.LOI):
        if v not in giong: sys.exit(f'Chưa chọn giọng cho vai {v}: thêm {v}="Tên giọng" (xem tts.list_preset_voices())')
        x=[np.zeros(int(.3*sr))]; t=.3; W=[]
        for vv,txt,*_ in m.LOI:
            if vv!=v: continue
            s=txt.replace('|',' '); y=cat_lang(np.asarray(tts.infer(text=s,voice=tts.get_preset_voice(giong[v])),dtype=np.float32),sr)
            ws=re.findall(r'\w+',s,re.U); k=np.array([len(w)+1 for w in ws],float); q=np.concatenate([[0],np.cumsum(k)/k.sum()])*len(y)/sr
            W+=[(w,round(t+q[i],3),round(t+q[i+1],3),1.0) for i,w in enumerate(ws)]
            x+=[y,np.zeros(int(.7*sr))]; t+=len(y)/sr+.7
        f=ra/f'{v}.mp3'; w_=str(f)+'.wav'; sf.write(w_,np.concatenate(x),sr); subprocess.run(['ffmpeg','-y','-v','error','-i',w_,str(f)],check=True); os.remove(w_)
        j=str(f)+'.chu.json'; json.dump(W,open(j,'w'),ensure_ascii=False); u=os.path.getmtime(f)+5; os.utime(j,(u,u)); print(v,giong[v],f'{t:.1f}s',len(W),'chữ')
    k=ra/'KHONG-LOI.txt'
    if k.exists(): k.unlink()
if __name__=='__main__': main()

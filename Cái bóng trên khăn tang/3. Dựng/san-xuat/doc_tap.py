"""Thu toàn bộ 42 đoạn bằng VieNeu repo, tái dùng model và lưu đệm từng câu.
Không chạy ASR hoặc dựng hình tự động. Sau khi thành công gọi chep/soat_giong theo repo.
--first/--last là đoạn cần chạy; không cần đọc lại các câu đã xong.
"""
import sys,os,re,json,hashlib,subprocess,time,argparse,importlib.util
from pathlib import Path
import numpy as np,soundfile as sf
HERE=Path(__file__).resolve().parent; ROOT=HERE.parents[2]; SK=ROOT/'.claude/skills/hieuai-truyen-ma'
sys.path[:0]=[str(SK/'scripts'),str(SK/'engine'),str(HERE)]
from giong_vieneu import cat_lang
from mo_hinh_offline import mo_hinh
from tap import VAI,DOC
def doc(s):
    for a,b in DOC.items():s=re.sub(rf'(?<!\w){a}(?!\w)',b,s)
    return s.replace('|',' ')
def loi_of(d):
    spec=importlib.util.spec_from_file_location('loi',d/'doan.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m.LOI
def run(tts,d,cache):
    sr=tts.sample_rate;loi=loi_of(d);out=d/'giong';out.mkdir(exist_ok=True)
    for v in dict.fromkeys(a[0] for a in loi):
        voice=VAI[v]['giong']; target=out/f'{v}.mp3'; jp=Path(str(target)+'.chu.json')
        fp=hashlib.sha256(json.dumps([voice,[(w,doc(w)) for r,w,*_ in loi if r==v]],ensure_ascii=False).encode()).hexdigest()
        mark=out/f'{v}.stamp'
        if target.is_file() and jp.is_file() and mark.is_file() and mark.read_text()==fp:continue
        x=[np.zeros(int(.3*sr),np.float32)];t=.3; W=[]
        for i,(vv,txt,*_) in enumerate(loi):
            if vv!=v:continue
            s=doc(txt); key=hashlib.sha256(('3.9.0|'+voice+'|'+s).encode()).hexdigest(); f=cache/(key+'.wav')
            if f.exists():
                y,rs=sf.read(f,dtype='float32'); assert rs==sr
            else:
                a=time.monotonic();raw=tts.infer(text=s,voice=tts.get_preset_voice(voice))
                y=cat_lang(np.asarray(raw,dtype=np.float32),sr)
                if y.ndim!=1 or not np.isfinite(y).all() or len(y)<.1*sr:raise ValueError(f'Giọng không hợp lệ {d.name} {v} dòng {i}')
                tmp=f.with_suffix('.tmp.wav');sf.write(tmp,y,sr,subtype='FLOAT');tmp.replace(f)
                print(d.name,v,i+1,'giây giọng',round(len(y)/sr,2),'giây máy',round(time.monotonic()-a,2),flush=True)
            ws=re.findall(r'\w+',txt,re.U);weights=np.array([len(w)+1 for w in ws],float);q=np.concatenate([[0],np.cumsum(weights)/weights.sum()])*len(y)/sr
            W.extend((w,round(t+q[j],3),round(t+q[j+1],3),1.0) for j,w in enumerate(ws))
            x.extend([y,np.zeros(int(.7*sr),np.float32)]);t+=len(y)/sr+.7
        wav=out/f'{v}.tmp.wav'; mp3=out/f'{v}.tmp.mp3'
        sf.write(wav,np.concatenate(x),sr)
        subprocess.run(['ffmpeg','-y','-v','error','-i',str(wav),str(mp3)],check=True)
        mp3.replace(target);wav.unlink();jp.write_text(json.dumps(W,ensure_ascii=False))
        tm=target.stat().st_mtime+5 if t<2.5 else target.stat().st_mtime-5
        os.utime(jp,(tm,tm));mark.write_text(fp)
        print('XONG GIỌNG',d.name,v,round(t,2),flush=True)
def main():
    a=argparse.ArgumentParser();a.add_argument('--first',type=int,default=1);a.add_argument('--last',type=int,default=42); opts=a.parse_args()
    ds=sorted(HERE.glob('doan-*'));cache=HERE/'giong-nhap';cache.mkdir(exist_ok=True)
    tts=mo_hinh()
    for v in VAI.values():tts.get_preset_voice(v['giong'])
    print('VieNeu READY; đã xác thực 9 preset',flush=True)
    for d in ds:
        if opts.first<=int(d.name.split('-')[1])<=opts.last:run(tts,d,cache)
if __name__=='__main__':main()

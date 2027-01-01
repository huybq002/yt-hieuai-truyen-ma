"""VoxCPM2 V5: LOI -> giọng từng vai trong định dạng engine. Linux CPU offline.
Không tự đổi giọng đã có; --trial ghi vào giong-vox-test. Mỗi vai dùng mẫu WAV được duyệt.
"""
import argparse, hashlib, importlib.util, json, os, re, subprocess, sys, wave
from pathlib import Path
HERE=Path(__file__).resolve().parent
def digest(p):
    with open(p,'rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
def fail(s): raise SystemExit(s)
def parts(text):
    words=text.split()
    return [' '.join(words[i:i+45]) for i in range(0,len(words),45)]
def main():
    p=argparse.ArgumentParser();p.add_argument('doan',type=Path);p.add_argument('--voices',type=Path,required=True);p.add_argument('--cache',type=Path,required=True);p.add_argument('--threads',type=int,default=7);p.add_argument('--trial',action='store_true');a=p.parse_args()
    d=a.doan.resolve(); config=a.voices.resolve(); C=json.loads(config.read_text()); root=a.cache.resolve()
    sys.path[:0]=[str(d),str(d.parent),str(HERE.parent/'engine')]
    sp=importlib.util.spec_from_file_location('doan',d/'doan.py'); m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
    try: import tap; DOC=getattr(tap,'DOC',{})
    except ImportError: DOC={}
    roles=list(dict.fromkeys(x[0] for x in m.LOI))
    out=d/('giong-vox-test' if a.trial else 'giong')
    # Validate the entire role set before producing anything. No implicit fallback.
    for v in roles:
        c=C.get(v)
        if not c or not c.get('reference') or not c.get('sha256') or not c.get('provenance'): fail('Thiếu mẫu/nguồn giọng cho vai '+v)
        if not a.trial and c.get('approved') is not True: fail('Vai chưa được người dùng duyệt: '+v)
        ref=(config.parent/c['reference']).resolve()
        if not ref.is_file() or digest(ref)!=c['sha256']: fail('Mẫu giọng sai SHA: '+v)
        if (out/f'{v}.mp3').exists(): fail('Đã có giọng, không ghi đè: '+v)
    out.mkdir(exist_ok=True)
    for v in roles:
        c=C[v]; ref=(config.parent/c['reference']).resolve(); beats=[]
        for row in m.LOI:
            if row[0]!=v: continue
            text=row[1].replace('|',' ')
            for old,new in DOC.items(): text=re.sub(rf'(?<!\\w){re.escape(old)}(?!\\w)',new,text)
            opt=row[3] if len(row)>3 and isinstance(row[3],dict) else {}
            style=opt.get('voxcpm_style',c.get('style','Natural Vietnamese narration, restrained suspense'))
            for chunk in parts(text):
                if chunk.strip(): beats.append({'text':chunk,'style':style})
        if not beats: fail('Không có lời: '+v)
        fingerprint=hashlib.sha256(json.dumps([beats,c['sha256']],sort_keys=True,ensure_ascii=False).encode()).hexdigest()[:20]
        work=d/'giong-vox-cache'/v/fingerprint;work.mkdir(parents=True,exist_ok=True); manifest=work/'manifest.json'; manifest.write_text(json.dumps(beats,ensure_ascii=False,indent=2))
        cmd=[sys.executable,str(HERE/'voxcpm2_offline.py'),'--manifest',str(manifest),'--output',str(work),'--reference',str(ref),'--reference-sha',c['sha256'],'--runtime',str(root/'voxcpm2-runtime/llama-b13880/llama-tts'),'--model',str(root/'voxcpm2-gguf/VoxCPM2-Q8_0.gguf'),'--projector',str(root/'voxcpm2-gguf/mmproj-VoxCPM2-BF16.gguf'),'--threads',str(a.threads)]
        subprocess.run(cmd,check=True)
        # Preserve natural dynamics; old engine's chep runs word alignment on MP3.
        raw=work/'joined.wav'
        with wave.open(str(raw),'wb') as o:
            o.setparams((1,2,48000,0,'NONE','not compressed'));o.writeframes(b'\0'*int(.3*48000*2))
            for i,b in enumerate(beats,1):
                with wave.open(str(work/f'vox-{i:02d}.wav')) as f:
                    if (f.getnchannels(),f.getsampwidth(),f.getframerate())!=(1,2,48000): fail('Định dạng WAV bất thường')
                    o.writeframes(f.readframes(f.getnframes()));o.writeframes(b'\0'*int(.7*48000*2))
        target=out/f'{v}.mp3';tmp=out/f'{v}.tmp.mp3'
        subprocess.run(['ffmpeg','-v','error','-y','-i',str(raw),'-c:a','libmp3lame','-b:a','192k',str(tmp)],check=True);tmp.replace(target)
        (out/f'{v}.voice.json').write_text(json.dumps({'engine':'VoxCPM2-Q8_0','reference_sha256':c['sha256'],'provenance':c['provenance'],'trial':a.trial,'manifest_sha256':digest(manifest)},ensure_ascii=False,indent=2))
        print(target,flush=True)
    print('Chạy tm.py chep và soát chữ bằng Whisper trước khi dựng; không dùng --doc-lai của VieNeu cho VoxCPM2.')
if __name__=='__main__':main()

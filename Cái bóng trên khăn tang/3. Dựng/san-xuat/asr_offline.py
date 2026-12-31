"""Dò chữ bằng Whisper local, giữ bản mốc cũ nếu dưới 90% hoặc câu quá ngắn."""
from pathlib import Path
import os,sys,json,re,difflib,subprocess,argparse,time
from faster_whisper import WhisperModel
from doc_tap import loi_of
S=Path(__file__).resolve().parent
def words(s):return re.findall(r'\w+',s.lower())
def main():
    p=argparse.ArgumentParser();p.add_argument('--first',type=int,default=1);p.add_argument('--last',type=int,default=42);p.add_argument('--wait',action='store_true');a=p.parse_args()
    m=WhisperModel(str(Path(os.environ['VIENEU_DIR'])/'whisper-turbo'),device='cpu',compute_type='int8',cpu_threads=3,local_files_only=True)
    for i in range(a.first,a.last+1):
        d=S/f'doan-{i:02d}';l=loi_of(d)
        for v in dict.fromkeys(x[0] for x in l):
            f=d/'giong'/f'{v}.mp3';j=Path(str(f)+'.chu.json');report=Path(str(f)+'.asr.json')
            while a.wait and not (f.exists() and j.exists()):time.sleep(5)
            if not f.exists() or not j.exists():continue
            if report.exists() and report.stat().st_mtime>f.stat().st_mtime:continue
            dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(f)]))
            target=words(' '.join(x[1] for x in l if x[0]==v))
            segments,_=m.transcribe(str(f),language='vi',temperature=0,word_timestamps=True,condition_on_previous_text=False,beam_size=3)
            w=[(x.word.strip(),round(x.start,3),round(x.end,3),round(x.probability,3)) for s in segments for x in (s.words or [])]
            observed=words(' '.join(x[0] for x in w));ratio=difflib.SequenceMatcher(None,target,observed,autojunk=False).ratio()
            ok=dur>=2.5 and ratio>=.90 and len(w)>0
            report.write_text(json.dumps({'ratio':round(ratio,4),'accepted':ok,'short':dur<2.5,'words':w,'target':' '.join(target),'observed':' '.join(observed)},ensure_ascii=False,indent=2))
            if ok:
                backup=Path(str(j)+'.rough'); 
                if not backup.exists():backup.write_bytes(j.read_bytes())
                j.write_text(json.dumps(w,ensure_ascii=False))
            print(d.name,v,round(ratio*100,1),'PASS' if ok else 'REVIEW',flush=True)
if __name__=='__main__':main()

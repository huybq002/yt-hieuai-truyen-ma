"""Ghép 42 đoạn tại chính 30 frame/s và master PCM V4 toàn tập một lần.
Không dùng AAC từng đoạn để tránh nối trễ tiếng. Output vẫn là REVIEW cho tới QA.
"""
import argparse,subprocess,json,re,tempfile,hashlib
from pathlib import Path
from scipy.io import wavfile
P=Path(__file__).resolve().parent
def run(*args):subprocess.run(args,check=True)
def probe(f):return json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(f)]))
def listing(files,secs=None):
    s=''
    for i,f in enumerate(files):
        s+="file '"+str(f.resolve()).replace("'","'\\''")+"'\n"
        if secs is not None:s+=f'duration {secs[i]:.9f}\n'
    return s
def loudness(f):
    a='loudnorm=I=-14:TP=-2:LRA=7'
    r=subprocess.run(['ffmpeg','-hide_banner','-i',str(f),'-vn','-af',a+':print_format=json','-f','null','-'],capture_output=True,text=True,check=True)
    return json.loads(re.findall(r'\{[^{}]+\}',r.stderr,re.S)[-1])
def main():
    a=argparse.ArgumentParser();a.add_argument('pieces',type=Path);a.add_argument('target',type=Path);a.add_argument('--test-count',type=int,choices=range(1,42));o=a.parse_args()
    count=o.test_count or 42
    if o.test_count and 'TEST' not in o.target.name:raise SystemExit('Tên tệp thử phải chứa TEST')
    ds=[(o.pieces/f'doan-{n:02d}.mp4').resolve() for n in range(1,count+1)]
    ms=[(P/f'doan-{n:02d}'/'ra/mix-v4.wav').resolve() for n in range(1,count+1)]
    if not all(x.is_file() for x in ds+ms):raise SystemExit('Thiếu video hoặc PCM, không ghép full.')
    ns=[];secs=[]
    for f,m in zip(ds,ms):
        j=probe(f);v=next(s for s in j['streams'] if s['codec_type']=='video')
        if (v['width'],v['height'],v['r_frame_rate'])!=(1920,1080,'30/1'):raise SystemExit(f'Sai chuẩn hình: {f}')
        n=int(v['nb_frames']);sr,x=wavfile.read(m,mmap=True)
        if sr!=48000 or x.shape!=(n*1600,2):raise SystemExit(f'Mốc hình/PCM không khớp {f}: {n} frames vs {x.shape}')
        ns.append(n);secs.append(n/30)
    o.target.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=o.target.resolve().parent) as td:
        d=Path(td);vl=d/'video.txt';al=d/'audio.txt';vl.write_text(listing(ds,secs));al.write_text(listing(ms,secs))
        # Optional pre-master uses exactly these PCM files and frame counts, verified by SHA.
        master=o.target.resolve().parent/'internal-full-v4-master.m4a'
        verified=False
        if count==42 and master.exists() and master.with_suffix('.json').exists():
            meta=json.loads(master.with_suffix('.json').read_text())
            verified=(meta['frames']==sum(ns) and len(meta['sources'])==42 and abs(meta['lufs']+14)<=.5 and meta['true_peak']<=-1
                and meta['audio_sha256']==hashlib.file_digest(master.open('rb'),'sha256').hexdigest()
                and all(s['samples']==n*1600 and s['sha256']==hashlib.file_digest(m.open('rb'),'sha256').hexdigest() for s,n,m in zip(meta['sources'],ns,ms)))
        tmp=o.target.with_name(o.target.stem+'.tmp.mp4')
        if verified:
            print('Dùng audio master 42 đoạn đã xác minh SHA',flush=True)
            run('ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(vl),'-i',str(master),'-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',str(tmp))
        else:
            pcm=d/'full.wav';run('ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(al),'-c:a','pcm_f32le',str(pcm))
            sr,x=wavfile.read(pcm,mmap=True)
            if sr!=48000 or x.shape!=(sum(ns)*1600,2):raise SystemExit(f'PCM ghép sai số mẫu: {x.shape}')
            j=loudness(pcm);af=f"loudnorm=I=-14:TP=-2:LRA=7:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=48000"
            run('ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(vl),'-i',str(pcm),'-map','0:v','-map','1:a','-c:v','copy','-af',af,'-c:a','aac','-b:a','192k','-movflags','+faststart',str(tmp))
        result=probe(tmp);v=next(s for s in result['streams'] if s['codec_type']=='video')
        if (v['width'],v['height'],v['r_frame_rate'],int(v['nb_frames']))!=(1920,1080,'30/1',sum(ns)):raise SystemExit('Sai tổng khung hình sau ghép')
        q=loudness(tmp)
        report=dict(frames=sum(ns),seconds=sum(ns)/30,segments=count,video={'width':1920,'height':1080,'fps':v['r_frame_rate'],'avg_fps':v['avg_frame_rate']},lufs=float(q['input_i']),true_peak=float(q['input_tp']),review=True)
        if abs(report['lufs']+14)>.5 or report['true_peak']>-1:raise SystemExit(f'Âm lượng full chưa đạt: {report}')
        tmp.replace(o.target);o.target.with_suffix('.qa.json').write_text(json.dumps(report,indent=2));print('BẢN REVIEW',json.dumps(report),flush=True)
if __name__=='__main__':main()

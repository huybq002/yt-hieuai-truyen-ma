import subprocess,json,re,hashlib,os,argparse
from pathlib import Path
from scipy.io import wavfile
p=Path(__file__).resolve().parent;a=argparse.ArgumentParser();a.add_argument('output',type=Path);d=a.parse_args().output.resolve();d.mkdir(parents=True,exist_ok=True);target=d/'internal-full-v4-master.m4a'; lst=d/'internal-audio-v4.txt';sources=[];frames=0
for i in range(1,43):
 f=p/f'doan-{i:02d}'/'ra/mix-v4.wav';sr,x=wavfile.read(f,mmap=True);assert sr==48000 and x.shape[1]==2 and x.shape[0]%1600==0
 frames+=x.shape[0]//1600;sources.append({'segment':i,'samples':x.shape[0],'sha256':hashlib.file_digest(f.open('rb'),'sha256').hexdigest(),'filename':str(f)})
lst.write_text(''.join(f"file '{s['filename']}'\n" for s in sources));print('frames',frames,flush=True)
base=['ffmpeg','-hide_banner','-f','concat','-safe','0','-i',str(lst)];af='loudnorm=I=-14:TP=-2:LRA=7'
r=subprocess.run(base+['-af',af+':print_format=json','-f','null','-'],capture_output=True,text=True,check=True);j=json.loads(re.findall(r'\{[^{}]+\}',r.stderr,re.S)[-1]);print('input',j,flush=True)
a=af+f":measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=48000"
tmp=target.with_suffix('.tmp.m4a');subprocess.run(base+['-v','error','-y','-af',a,'-c:a','aac','-b:a','192k','-movflags','+faststart',str(tmp)],check=True)
r=subprocess.run(['ffmpeg','-hide_banner','-i',str(tmp),'-af',af+':print_format=json','-f','null','-'],capture_output=True,text=True,check=True);q=json.loads(re.findall(r'\{[^{}]+\}',r.stderr,re.S)[-1]);print('master',q,flush=True);assert abs(float(q['input_i'])+14)<=.5 and float(q['input_tp'])<=-1
meta={'frames':frames,'seconds':frames/30,'lufs':float(q['input_i']),'true_peak':float(q['input_tp']),'sources':sources,'audio_sha256':hashlib.file_digest(tmp.open('rb'),'sha256').hexdigest()};tmp.replace(target);target.with_suffix('.json').write_text(json.dumps(meta,indent=2));print('verified',target,flush=True)

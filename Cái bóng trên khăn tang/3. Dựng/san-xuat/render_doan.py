"""Fallback do Chromium lỗi 403: render 30 mẫu riêng/giây từ engine khung.
Dùng sau khi đã dựng góc máy, chep, thoai, am và soi; không render đoạn chỉ có lời.
"""
from pathlib import Path
import os,sys,json,subprocess,tempfile
from concurrent.futures import ThreadPoolExecutor
HERE=Path(__file__).resolve().parent; SK=HERE.parents[2]/'.claude/skills/hieuai-truyen-ma'
d=Path(sys.argv[1]).resolve(); out=Path(sys.argv[2]).resolve()
os.chdir(d);sys.path[:0]=[str(SK/'engine'),str(HERE),str(d)]
# Approved 35-minute V4: real pauses and 30 source frames, no time-stretch of video.
if '--preview' not in sys.argv and d.name.startswith('doan-') and int(d.name.split('-')[1])>=13:
    subprocess.run([sys.executable,str(HERE/'nhip_v4.py'),str(d)],check=True)
from moc import CAT,J
from khung import khung
from nen_tap import N
NENS={k:v() for k,v in N.items()}
def svg(t):
    o=khung(t);defs,b=NENS[o['bg']]
    if o.get('nen2') or o.get('phu'):raise RuntimeError('Cần hỗ trợ lớp nền 2/phụ trước khi dựng cảnh này')
    cam=o['cam'].replace('px','').replace('deg','')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080" font-family="Be Vietnam Pro"><defs>{defs}</defs><g transform="{cam}">{b}{o["fg"]}</g>{o["tren"]}<rect width="1920" height="1080" fill="#000" opacity="{o["den"]}"/>{o["ui"]}</svg>'
if '--preview' in sys.argv:
    out.mkdir(exist_ok=True,parents=True)
    for i,(a,b) in enumerate(zip(CAT,CAT[1:])):
        q=out/f'{i:03}.svg';q.write_text(svg((a+b)/2))
        subprocess.run(['ffmpeg','-v','error','-y','-i',str(q),'-vf','scale=640:360','-frames:v','1',str(q.with_suffix('.png'))],check=True)
    sys.exit()
count=round(J['tong']*30);jobs=min(6,count)
with tempfile.TemporaryDirectory(prefix='render-',dir=str(d/'ra')) as tmp:
    p=Path(tmp);ranges=[(i*count//jobs,(i+1)*count//jobs) for i in range(jobs)]
    def render(i):
        a,b=ranges[i]; q=p/str(i);q.mkdir()
        v=p/f'part{i}.mp4'
        if os.environ.get('TM_RENDER_LEGACY')!='1':
            if os.environ.get('TM_RENDER_SPRITES')=='0':
                from render_nhanh import render_range
            else:
                from render_sprite import render_range
            render_range(a,b,v,NENS,khung)
        else:
            for j,f in enumerate(range(a,b)):(q/f'{j:05d}.svg').write_text(svg(f/30))
            subprocess.run(['ffmpeg','-y','-v','error','-framerate','30','-i',str(q/'%05d.svg'),'-vf','format=yuv420p','-c:v','libx264','-threads','1','-preset','fast','-crf','17','-frames:v',str(b-a),str(v)],check=True)
        print('XONG',i+1,'/',jobs,flush=True);return v
    with ThreadPoolExecutor(max_workers=jobs) as ex:vs=list(ex.map(render,range(jobs)))
    l=p/'concat.txt';l.write_text(''.join(f"file '{v}'\n" for v in vs))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(l),'-c','copy','-movflags','+faststart',str(out)],check=True)

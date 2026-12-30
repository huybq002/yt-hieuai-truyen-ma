"""Fallback for missing Chromium. Use the repo's khung.py/canh/M/dien/PD, native 30 FPS.
Renders native 900 frames; ffmpeg librsvg decodes SVG. Parallel contiguous pieces, no interpolated frames.
Usage: python render_librsvg.py output.mp4 [--preview]
"""
import os,sys,subprocess,tempfile,re,math,json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
HERE=Path(__file__).resolve().parent; SK=HERE.parents[2]/'.claude/skills/hieuai-truyen-ma'
os.chdir(HERE);sys.path[:0]=[str(SK/'engine'),str(HERE.parent),str(HERE)]
from khung import khung
from nen_tap import N
from moc import CAT
NENS={k:v() for k,v in N.items()}
def svg(t):
    o=khung(t);d,b=NENS[o['bg']]
    cam=o['cam'].replace('px','').replace('deg','')
    # repo camera uses CSS translate/rotate/scale; same transform in SVG user coordinates.
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080" font-family="Be Vietnam Pro"><defs>{d}</defs><g transform="{cam}">{b}{o["fg"]}</g>{o["tren"]}<rect width="1920" height="1080" fill="#000" opacity="{o["den"]}"/>{o["ui"]}</svg>'
def main():
    out=Path(sys.argv[1]).resolve()
    if '--preview' in sys.argv:
        out.mkdir(parents=True,exist_ok=True)
        for i,(a,b) in enumerate(zip(CAT,CAT[1:])):
            t=(a+b)/2;p=out/f'{i:02d}.svg';p.write_text(svg(t),encoding='utf-8')
            subprocess.run(['ffmpeg','-v','error','-y','-i',str(p),'-vf','scale=640:360','-frames:v','1',str(p.with_suffix('.png'))],check=True)
        return
    # MOC timeline and 900 independent frames. Segments rendered in parallel.
    with tempfile.TemporaryDirectory(prefix='tang-v3-') as td:
        p=Path(td); dirs=[]
        jobs=6
        for j in range(jobs):
            q=p/str(j);q.mkdir();dirs.append(q)
            for i in range(900//jobs):
                f=j*(900//jobs)+i;(q/f'{i:04d}.svg').write_text(svg(f/30),encoding='utf8')
        def render(j):
            q=dirs[j];v=p/f'part{j}.mp4'
            subprocess.run(['ffmpeg','-y','-v','error','-framerate','30','-i',str(q/'%04d.svg'),'-vf','format=yuv420p','-c:v','libx264','-threads','1','-preset','fast','-crf','17','-frames:v','150',str(v)],check=True)
            print('xong',j+1,'/6',flush=True);return v
        with ThreadPoolExecutor(max_workers=6) as ex: vs=list(ex.map(render,range(jobs)))
        l=p/'concat.txt';l.write_text(''.join(f"file '{v}'\n" for v in vs))
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(l),'-c','copy','-movflags','+faststart',str(out)],check=True)
if __name__=='__main__':main()

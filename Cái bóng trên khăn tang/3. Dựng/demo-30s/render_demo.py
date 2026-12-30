"""Render scene SVGs with ffmpeg/librsvg if Chromium is not present.
Run: python render_demo.py /path/to/output.mp4 [fps animation, default 15].
Output 1920x1080, 30fps; animation 15 frames per second by default."""
import sys,subprocess,tempfile
from pathlib import Path
from canh_demo import frame
out=Path(sys.argv[1]).resolve()
fps=int(sys.argv[2]) if len(sys.argv)>2 else 15
with tempfile.TemporaryDirectory(prefix='khan-tang-') as td:
 p=Path(td)
 for i in range(30*fps):(p/f'{i:04d}.svg').write_text(frame(i/fps),encoding='utf-8')
 subprocess.run(['ffmpeg','-y','-v','error','-framerate',str(fps),'-i',str(p/'%04d.svg'),'-vf','fps=30,format=yuv420p','-c:v','libx264','-preset','fast','-crf','18','-threads','4','-t','30','-movflags','+faststart',str(out)],check=True)

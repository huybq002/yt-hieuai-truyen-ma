"""Native 900-frame render, not interpolation. FFmpeg + librsvg fallback."""
import sys,subprocess,tempfile
from pathlib import Path
from canh_v2 import frame
out=Path(sys.argv[1]).resolve()
with tempfile.TemporaryDirectory(prefix='khan-tang-v2-') as td:
 p=Path(td)
 for i in range(900):
  (p/f'{i:04d}.svg').write_text(frame(i/30),encoding='utf-8')
 subprocess.run(['ffmpeg','-y','-v','error','-threads','6','-framerate','30','-i',str(p/'%04d.svg'),'-vf','format=yuv420p,noise=alls=3:allf=t+u','-c:v','libx264','-preset','fast','-crf','18','-threads','5','-t','30','-movflags','+faststart',str(out)],check=True)

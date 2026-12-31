"""Dựng câu hỏi mở đầu từ đồ họa V3, giọng Thiện Minh đã thu offline."""
import sys,math,subprocess,tempfile,argparse,html
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
SK=HERE.parents[2]/'.claude/skills/hieuai-truyen-ma'
sys.path[:0]=[str(SK/'engine'),str(SK/'scripts'),str(HERE.parent),str(HERE)]
from mo_dau_kenh import validate_question
import tap  # đăng ký nhân vật V3 trước khi gọi cảnh
from canh_cau import hook,F
from nen_tap import N
from canh import rect
from intro_kenh import probe
QUESTION='Nếu cái bóng trên vách đưa tay chạm vào khăn tang của bạn, liệu bạn có dám quay đầu lại?'
def main():
    p=argparse.ArgumentParser();p.add_argument('wav');p.add_argument('output');a=p.parse_args()
    q=validate_question(QUESTION)
    dur=float(probe(a.wav)['format']['duration'])
    n=math.ceil((dur+.68)*30);length=n/30
    defs,bg=N['gian_tang']()
    out=Path(a.output).resolve()
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        t=Path(tmp)
        for i in range(n):
            x=i/30;u=x/length;zoom=1.015+.065*u
            view=f'translate(960 540) scale({zoom:.5f}) translate(-960 -540)'
            # Hai dòng theo cụm nghĩa, hiện đồng thời, không lộ đáp án.
            fade=min(1,x/.26,(length-x)/.23);fade=max(0,fade)
            lines=['Nếu cái bóng trên vách đưa tay chạm vào khăn tang của bạn,','liệu bạn có dám quay đầu lại?']
            caption='<rect x="140" y="876" width="1640" height="139" rx="16" fill="#090c12" opacity=".80"/>'
            for j,line in enumerate(lines):
                caption+=f'<text x="960" y="{932+j*51}" text-anchor="middle" font-family="Noto Sans" font-size="43" font-weight="600" fill="#fff8e9">{html.escape(line)}</text>'
            s=f'<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080"><defs>{defs}{F}</defs><g transform="{view}">{bg}{hook(x,0,length)}</g>{rect(0,0,1920,1080,"url(#v_moi)") }<g opacity="{fade}">{caption}</g><rect width="1920" height="1080" fill="#070910" opacity="{max(0,1-x/.30,1-(length-x)/.23):.3f}"/></svg>'
            (t/f'{i:04}.svg').write_text(s,encoding='utf8')
        # Narrator is foreground; stretch the already licensed V4 wind under this extra scene.
        wind=SK/'assets/am-thanh/gio.ogg'
        af=f'[1:a]adelay=250:all=1,apad=whole_dur={length},atrim=duration={length},aformat=sample_rates=48000:channel_layouts=stereo[voice];[2:a]volume=0.04,afade=t=in:d=0.3,afade=t=out:st={length-.4}:d=0.4,atrim=duration={length}[wind];[voice][wind]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-2:LRA=7,aresample=48000[a]'
        subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',str(t/'%04d.svg'),'-i',a.wav,'-stream_loop','-1','-i',str(wind),'-filter_complex',af,'-map','0:v','-map','[a]','-vf','format=yuv420p','-c:v','libx264','-threads','6','-preset','fast','-crf','17','-frames:v',str(n),'-c:a','aac','-b:a','192k','-t',str(length),'-movflags','+faststart',str(out)],check=True)
    print('Hook',n,'frames',length,'s',flush=True)
if __name__=='__main__':main()

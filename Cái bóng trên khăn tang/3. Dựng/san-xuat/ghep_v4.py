"""Ghép 42 đoạn, giữ hình, master một lần. Chỉ tạo bản REVIEW đến khi đội dựng nghe/soi đạt."""
import argparse,subprocess,json,re,tempfile
from pathlib import Path
def cmd(*args):subprocess.run(args,check=True)
def main():
    a=argparse.ArgumentParser();a.add_argument('pieces',type=Path);a.add_argument('target',type=Path);o=a.parse_args()
    ds=[(o.pieces/f'doan-{n:02d}.mp4').resolve() for n in range(1,43)]
    if not all(x.is_file() for x in ds):raise SystemExit('Thiếu đoạn video; không ghép bản full')
    for f in ds:
        j=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(f)]));v=next(s for s in j['streams'] if s['codec_type']=='video')
        if (v['width'],v['height'],v['r_frame_rate'])!=(1920,1080,'30/1'):raise SystemExit(f'Sai chuẩn hình: {f}')
    with tempfile.TemporaryDirectory(dir=o.target.resolve().parent) as td:
        d=Path(td);lst=d/'concat.txt';lst.write_text(''.join("file '"+str(f).replace("'","'\\''")+"'\n" for f in ds))
        joined=d/'joined.mp4';cmd('ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(lst),'-c','copy',str(joined))
        af='loudnorm=I=-14:TP=-2:LRA=7'
        r=subprocess.run(['ffmpeg','-hide_banner','-i',str(joined),'-vn','-af',af+':print_format=json','-f','null','-'],capture_output=True,text=True,check=True)
        j=json.loads(re.findall(r'\{[^{}]+\}',r.stderr,re.S)[-1])
        af+=f":measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=48000"
        cmd('ffmpeg','-v','error','-y','-i',str(joined),'-map','0:v','-map','0:a','-c:v','copy','-af',af,'-c:a','aac','-b:a','192k','-movflags','+faststart',str(o.target))
    print('Bản full REVIEW: kiểm loudness và toàn bộ cảnh/thoại trước khi giao')
if __name__=='__main__':main()

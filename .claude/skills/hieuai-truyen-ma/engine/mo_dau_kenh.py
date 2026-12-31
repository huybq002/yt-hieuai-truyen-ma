"""Quy chuẩn mở đầu bắt buộc: intro 6,4s -> câu hỏi -> truyện. Không mã hóa lại thân phim."""
import argparse,hashlib,json,subprocess,tempfile
from pathlib import Path
from fractions import Fraction
FPS=30
INTRO_PATH=Path(__file__).resolve().parents[1]/'assets/intro/Intro_Truyen_Ma_Vung_Nui_1080p30.mp4'
INTRO_SHA256='606d7fca6891350a981a073d00eb732496a2801f693c91ad69eb22c9fc805ec6'
def require_intro(path=INTRO_PATH):
    path=Path(path)
    if not path.is_file():
        raise ValueError(f'Thiếu intro chuẩn trong repo: {path}. Lấy lại file từ Git, không tự dựng bản thay thế.')
    if hashlib.sha256(path.read_bytes()).hexdigest()!=INTRO_SHA256:
        raise ValueError(f'Intro không đúng bản đã chốt: {path}. Lấy lại file chuẩn từ Git.')
    if video_info(path)!=192:
        raise ValueError('Intro chuẩn phải đúng 192 khung ở 30 FPS')
    return path.resolve()
def run(*args): subprocess.run(args,check=True)
def video_info(path):
    streams=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(path)]))['streams']
    v=next(s for s in streams if s['codec_type']=='video')
    a=next(s for s in streams if s['codec_type']=='audio')
    if (v['width'],v['height'],v['avg_frame_rate'],v['codec_name'],a['codec_name'],a['sample_rate'],a['channels'])!=(1920,1080,'30/1','h264','aac','48000',2):
        raise ValueError(f'Chuẩn video/audio không phù hợp: {path}')
    return int(v['nb_frames'])
def validate_question(question):
    question=question.strip()
    if not question.endswith('?') or not 5<=len(question.split())<=32:
        raise ValueError('Câu hỏi dẫn truyện phải 5–32 từ, kết thúc bằng ?; không tiết lộ đáp án.')
    return question
def fileline(p):
    return "file '"+str(p).replace("'", "'\\''")+"'\n"
def assemble(intro,hook,body,output,question):
    validate_question(question)
    paths=[require_intro(intro),Path(hook).resolve(),Path(body).resolve()]
    output=Path(output).resolve()
    if output in paths:raise ValueError('Không ghi đè video nguồn')
    n=[video_info(x) for x in paths]
    if n[0]!=192 or not 90<=n[1]<=450:raise ValueError('Intro phải đúng 192 khung, câu hỏi 3–15 giây')
    output.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        tmp=Path(tmp); vids=[]
        for i,p in enumerate(paths):
            v=tmp/f'{i}.mp4'
            run('ffmpeg','-v','error','-y','-i',str(p),'-map','0:v:0','-an','-c','copy',str(v))
            vids.append(v)
        def concat(items,file):
            file.write_text(''.join(fileline(p)+(f'duration {frames/FPS:.9f}\n' if i<2 else '') for i,(p,frames) in enumerate(zip(items,n))),encoding='utf8')
        concat(vids,tmp/'v.txt');concat(paths,tmp/'a.txt')
        run('ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(tmp/'v.txt'),'-f','concat','-safe','0','-i',str(tmp/'a.txt'),'-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart',str(output))
    assert video_info(output)==sum(n),'Thiếu khung hoặc sai FPS'
    run('ffmpeg','-v','error','-ss',str(max(0,(n[0]+n[1])/FPS-1)),'-i',str(output),'-t','3','-f','null','-')
    print('GHEP INTRO + HOOK + TRUYEN',n,'frames,',sum(n)/FPS,'seconds',flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('intro');p.add_argument('hook');p.add_argument('body');p.add_argument('output');p.add_argument('--question',required=True);a=p.parse_args()
    assemble(a.intro,a.hook,a.body,a.output,a.question)

"""Bổ sung nhịp nghỉ tự nhiên cho các đoạn chưa dựng, gần 35 phút.
Không thay text, file giọng hay mốc từ ASR. Nạp lại timeline gốc và trộn đúng mốc mới.
"""
import argparse,json,re,runpy,sys,os,subprocess,fcntl
from pathlib import Path
P=Path(__file__).resolve().parent;SK=P.parents[2]/'.claude/skills/hieuai-truyen-ma'
def main():
    a=argparse.ArgumentParser();a.add_argument('segment',type=Path);a.add_argument('--gap',type=float,default=.45);o=a.parse_args()
    d=o.segment.resolve();os.chdir(d);sys.path[:0]=[str(SK/'engine'),str(P),str(d)]
    lock=open(d/'ra/pace-v4.lock','a');fcntl.flock(lock,fcntl.LOCK_EX)
    stamp=d/'ra/pace-v4.json'
    if stamp.exists():
        j=json.loads(stamp.read_text())
        if j['gap']==o.gap:print('Nhịp V4 đã chuẩn bị',flush=True);return
        raise SystemExit('Không đổi nhịp hai lần; phục hồi timeline trước.')
    from nap import doan,VAI
    j=json.loads((d/'ra/dong.json').read_text())
    n=sum(len(re.findall(r'\w+',x[1])) for x in doan.LOI if x[0]=='KE');sec=sum(x['kt']-x['bd'] for x in j['doan'] if x['vai']=='KE')
    old=j['tong'];rate=n/sec*60 if sec else 190
    if rate<185 or rate>195:VAI['KE']['nhip']*=max(.90,min(1.10,190/rate))
    # Add 0.45 seconds between lines; do not alter words, recorded voice or music content.
    doan.LOI=[(x[0],x[1],x[2]+o.gap,*x[3:]) for x in doan.LOI]
    runpy.run_path(str(SK/'engine/thoai.py'),run_name='__main__')
    subprocess.run([sys.executable,str(SK/'engine/am.py')],check=True)
    py=Path(os.environ.get('VIENEU_ENV',str(P.parents[3]/'vieneu-env')))/'bin/python'
    # In this workspace ENV is not inherited by the running batch; discover approved local venv explicitly.
    if not py.exists():
        py=P.parents[3]/'vieneu-env/bin/python'
    if not py.exists():raise SystemExit('Thiếu môi trường mix V4')
    subprocess.run([str(py),str(P.parents[2]/'.claude/skills/horror-sound-designer/scripts/mix_v4.py'),'ra'],check=True)
    j=json.loads((d/'ra/dong.json').read_text());stamp.write_text(json.dumps({'gap':o.gap,'old_seconds':old,'seconds':j['tong'],'narrator_rate_before':rate},indent=2))
    print('Nhip V4',d.name,old,'->',j['tong'],flush=True)
if __name__=='__main__':main()

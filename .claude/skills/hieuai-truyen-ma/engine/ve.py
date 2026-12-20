"""Vẽ SVG ra PNG bằng Chromium của Playwright (không cần mở trình duyệt của người dùng)."""
import subprocess,os,tempfile
DAY=os.path.dirname(os.path.abspath(__file__))
def chup(svg,out,w,h,scale=1,trong=False):
    fd,p=tempfile.mkstemp(suffix='.svg'); os.close(fd); open(p,'w',encoding='utf8').write(svg)
    try: subprocess.run(['node',DAY+'/chup.mjs',p,os.path.abspath(out),str(w),str(h),str(scale),'1' if trong else '0'],check=True,timeout=180)
    finally: os.remove(p)

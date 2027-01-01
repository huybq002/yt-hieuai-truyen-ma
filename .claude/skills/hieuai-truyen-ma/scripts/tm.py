#!/usr/bin/env python3
"""Lệnh duy nhất để làm một tập. Chạy:  $PY tm.py <lệnh> <thư mục đoạn> …
  moi  <nơi lưu> "<Tên truyện>"   tạo thư mục tập mới
  soat-truyen <thư mục tập>        soát bảng giữ người nghe trong dàn ý (dung-het tự chạy)
  them <thư mục đoạn mới>          thêm đoạn kế tiếp (chép khuôn trống)
  dem  <đoạn>                      đếm chữ, thời lượng, credit theo từng vai (chưa tạo gì)
  loi  <đoạn>                      ghi lời sạch từng vai để dán vào ancavn (khối ≤ 4.000 ký tự)
  nhap <đoạn>                      giọng nháp miễn phí của máy (Mac: Linh, Windows: An) để xem trước
  giong-vox <đoạn> --voices <voices.json> --cache <model-cache> [--trial]  VoxCPM2 offline
  chep <đoạn>                      dò giờ từng chữ của file giọng
  thoai|moc|am <đoạn>              chạy riêng từng bước
  nen  <đoạn|-> [tên…]             vẽ nền riêng của tập (nen_tap.py); "-" = vẽ lại nền của kho
  xem  <đoạn> [giây…]              bảng ảnh xem thử (không ghi giây = mỗi góc máy 1 ảnh)
  nhanh <đoạn>                     dựng bản xem nhanh nhỏ (nửa số khung)
  dung <đoạn> [số luồng]           dựng trọn đoạn + tự soi
  soi  <đoạn>                      tự soi lại
  dung-het <thư mục tập>           vẽ nền rồi dựng lần lượt mọi đoạn (đoạn chưa đổi thì giữ); chạy lại được
  ghep <thư mục tập>               xuất full bắt buộc intro + câu hỏi + truyện
  ghep-than <thư mục tập>          bản kiểm thân phim chưa intro/hook (không dùng đăng)
  gui  <thư mục tập> [MB=380]      nén bản 1080p cho vừa mức gửi trong app (mặc định 380 MB)
  kho                              in danh sách nhân vật, nền, tiếng động đang có"""
import sys,os,subprocess,json,re,glob,shutil,unicodedata
os.environ['PYTHONUTF8']='1'
if not sys.flags.utf8_mode: sys.exit(subprocess.run([sys.executable,'-X','utf8',*sys.argv]).returncode)   # Windows mặc định không phải UTF-8: chữ Việt sẽ hỏng
WIN=sys.platform=='win32'
HERE=os.path.dirname(os.path.abspath(__file__)).replace('\\','/'); SK=os.path.dirname(HERE); EN=SK+'/engine'; PY=sys.executable
def ch(ds,cwd=None,**k):
    r=subprocess.run(ds,cwd=cwd,env=dict(os.environ,PYTHONPATH=EN,PYTHONDONTWRITEBYTECODE='1'),**k)
    if r.returncode: sys.exit(r.returncode)
    return r
py=lambda f,*a,cwd=None:ch([PY,f'{EN}/{f}.py',*map(str,a)],cwd)
def nap(d):
    sys.path[:0]=[EN]; sys.dont_write_bytecode=True; os.chdir(d); import nap; return nap
chu=lambda s:re.findall(r'\w+',s.replace('|',' '),re.U)
sach=lambda s:re.sub(r'\s+',' ',s.replace('|',' ')).strip()
def do(f): s=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128=peak=true:framelog=quiet','-f','null','-'],capture_output=True).stderr.decode('utf8','replace'); return float(re.findall(r'I:\s+(-?[\d.]+)',s)[-1])
def master(vao,ra):
    g=-14-do(vao)
    for _ in range(4): # bù dần tới đúng −14 LUFS
        ch(['ffmpeg','-y','-v','error','-i',vao,'-af',f'volume={g:.2f}dB,aresample=192000,alimiter=limit=0.82:attack=10:release=200:asc=1:level=false,aresample=48000','-c:a','pcm_s24le',ra]); l=do(ra)
        if abs(l+14)<.15: break
        g+=-14-l
    ep=ep_dinh(vao,g); print(f'độ to {l:.1f} LUFS | bộ chặn đỉnh phải ép {ep:.1f}% thời lượng'+(' – DỄ BỊ RÈ, xem references/am-thanh.md' if ep>1 else ''))
def ep_dinh(f,g):
    """% số khúc 10 ms mà sau khi bù g dB đỉnh vượt trần hơn 1,5 dB (bộ chặn phải ép mạnh → rè)"""
    import numpy as np
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    n=len(x)//960; a=np.abs(x[:n*960]).reshape(n,960).max(1)*10**(g/20); return 100*float((a>.82*10**(1.5/20)).mean())
def xoa(f):
    try: os.remove(f)
    except PermissionError: sys.exit('File đang mở ở chương trình khác, đóng video rồi chạy lại: '+f)
def lam_ram(ds,ra):
    """Máy không có giọng tiếng Việt: tiếng ngân thay lời, mỗi chữ một tiếng, kèm giờ từng chữ → vẫn xem được hình, phụ đề, nhịp."""
    import numpy as np; from scipy.io import wavfile
    sr=24000; x=[np.zeros(int(.3*sr))]; t=.3; W=[]
    for s in ds:
        for w in re.findall(r'\w+|[,.…?!;:]+',s):
            if re.match(r'\w',w):
                n=int(.25*sr); k=np.arange(n)/sr; f=150+25*(sum(map(ord,w))%5); x+=[.3*np.sin(np.pi*k/.25)**.6*(np.sin(6.283*f*k)+.4*np.sin(12.566*f*k)),np.zeros(int(.04*sr))]; W.append((w,round(t,3),round(t+.25,3),1.0)); t+=.29
            else: x.append(np.zeros(int(.25*sr))); t+=.25
        x.append(np.zeros(int(.7*sr))); t+=.7
    v=ra+'.wav'; wavfile.write(v,sr,np.concatenate(x).astype(np.float32)); ch(['ffmpeg','-y','-v','error','-i',v,ra]); os.remove(v); json.dump(W,open(ra+'.chu.json','w'),ensure_ascii=False); u=os.path.getmtime(ra)+5; os.utime(ra+'.chu.json',(u,u))
def may_doc(ds,ra):
    """Giọng tiếng Việt có sẵn của máy (Mac: Linh, Windows: An). Trả False nếu máy chưa có giọng."""
    if os.environ.get('TRUYENMA_KHONG_GIONG'): return False
    if sys.platform=='darwin':
        g=re.search(r'^(.+?)\s+vi_VN',subprocess.run(['say','-v','?'],capture_output=True,text=True).stdout,re.M)
        if not g: return False
        v=ra+'.aiff'; ch(['say','-v',g[1],'-r','170','-o',v,' [[slnc 700]] '.join(ds)])
    elif WIN:
        v=ra+'.wav'; j=ra+'.txt'; open(j,'w',encoding='utf8').write('\n'.join(ds)); r=subprocess.run(['powershell.exe','-NoProfile','-ExecutionPolicy','Bypass','-File',HERE+'/giong_win.ps1',os.path.abspath(j),os.path.abspath(v)],capture_output=True); os.remove(j)
        if r.returncode or not os.path.exists(v):
            if r.returncode!=3: print('Giọng của Windows báo lỗi:',r.stderr.decode('utf8','replace')[-300:])
            return False
    else: return False
    ch(['ffmpeg','-y','-v','error','-i',v,ra]); os.remove(v); return True
def ghep1(h,a,ra): ch(['ffmpeg','-y','-v','error','-i',h,'-i',a,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','-shortest',ra])
def blocks(ds,n=4000):
    k=[];b=''
    for s in ds:
        if b and len(b)+2+len(s)>n: k.append(b);b=''
        b+=('\n\n' if b else '')+s
    return k+[b]
def main():
    if len(sys.argv)<2 or sys.argv[1] in('-h','--help'): return print(__doc__)
    l,*a=sys.argv[1:]
    if l=='kho':
        sys.path.insert(0,EN); import nhanvat,nen; print('NHÂN VẬT'); [print(f'  {k:8} {c["ten"]} – {c["tuoi"]}') for k,c in nhanvat.C.items()]; print('NỀN (ngày:',', '.join(sorted(nen.NGAY))+')'); print('  '+', '.join(sorted(f[:-4] for f in os.listdir(SK+'/assets/nen') if f.endswith('.png')))); s=open(EN+'/am.py').read(); print('TIẾNG ĐỘNG\n  '+', '.join(f'{x} ({y})' for x,y in re.findall(r"'(\w+)':\([^\n]*?,\.\d+,'([^']+)'\)",s))); return
    if l=='moi':
        g=os.path.join(os.path.abspath(a[0]),re.sub(r'\s+',' ',re.sub(r'[\\/:*?"<>|]',' ',a[1])).strip(' .'))   # bỏ ký tự Windows không cho đặt tên
        if os.path.exists(g): sys.exit('Đã có thư mục này: '+g)
        for x in('1. Truyện','2. Video'): os.makedirs(f'{g}/{x}')
        shutil.copytree(SK+'/templates/tap-trong',g+'/3. Dựng'); shutil.move(g+'/3. Dựng/00-dan-y.md',g+'/1. Truyện/00-dan-y.md'); f=g+'/3. Dựng/tap.py'; s=open(f).read().replace("'__TEN__'",repr(a[1])); open(f,'w').write(s); shutil.move(g+'/3. Dựng/TIEN-DO.md',g+'/TIEN-DO.md'); return print(g)
    if l=='soat-truyen': sys.exit(subprocess.run([PY,HERE+'/soat_truyen.py',os.path.abspath(a[0])]).returncode)
    if l=='them':
        d=os.path.abspath(a[0]); 
        if os.path.exists(d): sys.exit('Đã có: '+d)
        os.makedirs(d); shutil.copy(SK+'/templates/tap-trong/doan-01/doan.py',d); return print(d)
    if l=='nen' and a[0]=='-': return py('nen',*a[1:])
    if l in ('ghep','ghep-than'):
        g=os.path.abspath(a[0]); D=sorted(glob.glob(g+'/3. Dựng/doan-*')); T=g+'/3. Dựng/_ghep'; os.makedirs(T,exist_ok=True); nh=False
        if not D: sys.exit('Không có đoạn truyện để ghép')
        md=g+'/3. Dựng/mo-dau'
        if l=='ghep':
            qpath=md+'/question.txt'; hook=md+'/hook.mp4'
            if not os.path.isfile(qpath) or not os.path.isfile(hook):
                sys.exit('Thiếu câu hỏi mở đầu: chuẩn bị mo-dau/question.txt và mo-dau/hook.mp4 bằng VoxCPM2 cùng mẫu người kể, theo references/intro-kenh.md.')
            question=open(qpath,encoding='utf8').read().strip()
            sys.path.insert(0,EN)
            from mo_dau_kenh import validate_question,video_info,require_intro
            validate_question(question)
            if not 90<=video_info(hook)<=450: sys.exit('Cảnh câu hỏi phải dài 3–15 giây')
            intro=require_intro()  # luôn dùng chính file intro đã duyệt trong Git, không render lại
        import numpy as np; from scipy.io import wavfile
        w=[];ds=[]
        for d in D:
            if not os.path.exists(d+'/ra/hinh.mp4'): sys.exit('Chưa dựng: '+d)
            n=int(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',d+'/ra/hinh.mp4'],capture_output=True,text=True).stdout.strip().strip(',')); x=wavfile.read(d+'/ra/mix.wav')[1]; m=n*1600; x=np.pad(x,((0,max(0,m-len(x))),(0,0)))[:m]; w.append(x); ds.append("file '"+(d+'/ra/hinh.mp4').replace('\\','/').replace("'","'\\''")+"'"); nh|=json.load(open(d+'/ra/dong.json'))['nhap']
        open(T+'/ds.txt','w',newline='\n').write('\n'.join(ds)); wavfile.write(T+'/mix.wav',48000,np.concatenate(w)); master(T+'/mix.wav',T+'/chot.wav'); ch(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',T+'/ds.txt','-c','copy',T+'/hinh.mp4'])
        ra=f'{g}/2. Video/{os.path.basename(g)}'+(' (giọng nháp)' if nh else '')+(' (chưa intro)' if l=='ghep-than' else '')+'.mp4'
        if l=='ghep-than': ghep1(T+'/hinh.mp4',T+'/chot.wav',ra)
        else:
            body=T+'/than.mp4'; ghep1(T+'/hinh.mp4',T+'/chot.wav',body)
            py('mo_dau_kenh',intro,hook,body,ra,'--question',question)
        shutil.rmtree(T); return print(len(D),'đoạn →',ra)
    if l=='dung-het':
        g=os.path.abspath(a[0])+'/3. Dựng'; D=sorted(glob.glob(glob.escape(g)+'/doan-*')); loi=[]
        if not D: sys.exit('Không có đoạn nào trong '+g)
        if subprocess.run([PY,HERE+'/soat_truyen.py',os.path.dirname(g)]).returncode==1: sys.exit('Chưa dựng: sửa bảng giữ người nghe hoặc kịch bản trước.')   # 2 = tập cũ chưa có bảng, vẫn dựng
        if os.path.exists(g+'/nen_tap.py'): ch([PY,__file__,'nen',D[0]])
        chung=glob.glob(glob.escape(g)+'/*.py')
        for d in D:
            ten=os.path.basename(d); o=f'{d}/{ten}.mp4'; nguon=chung+[d+'/doan.py']+glob.glob(glob.escape(d)+'/giong/*')
            if os.path.exists(o) and os.path.exists(d+'/ra/hinh.mp4') and os.path.getmtime(o)>max(map(os.path.getmtime,[q for q in nguon if not q.endswith('anh_bia.py')])): print('giữ',ten,flush=True); continue
            os.makedirs(d+'/ra',exist_ok=True)
            with open(d+'/ra/dung.log','w') as f: r=subprocess.run([PY,__file__,'dung',d,str(os.cpu_count() or 4)],stdout=f,stderr=subprocess.STDOUT)
            print('LỖI' if r.returncode else 'xong',ten,f'(xem {d}/ra/dung.log)' if r.returncode else '',flush=True)
            if r.returncode: loi.append(ten)
        if loi: sys.exit('Đoạn dựng lỗi: '+', '.join(loi))
        return
    if l=='gui':
        g=os.path.abspath(a[0]); ten=os.path.basename(g); f=f'{g}/2. Video/{ten}.mp4'; mb=float(a[1]) if len(a)>1 else 380; o=f'{g}/2. Video/{ten} - 1080p gửi.mp4'
        if not os.path.exists(f): sys.exit('Chưa ghép: '+f)
        if os.path.getsize(f)<=mb*1048576: return print('Bản gốc đã vừa, gửi thẳng:',f)
        import tempfile
        hoi=lambda *q:float(subprocess.run(['ffprobe','-v','error',*q,'-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(','))
        dai=hoi('-show_entries','format=duration'); tieng=hoi('-select_streams','a','-show_entries','stream=bit_rate')
        v=int((mb*1048576*8/dai-tieng)*.98/1000)
        with tempfile.TemporaryDirectory() as tm_:
            chung=['ffmpeg','-y','-v','error','-i',f,'-c:v','libx264','-preset','medium','-tune','animation','-b:v',f'{v}k','-pix_fmt','yuv420p','-passlogfile',tm_+'/p']
            ch(chung+['-pass','1','-an','-f','null',os.devnull]); ch(chung+['-pass','2','-c:a','copy','-movflags','+faststart',o])
        return print(f'{o} | {os.path.getsize(o)/1048576:.0f} MB, video {v} kbit/s')
    if not a: sys.exit(__doc__)
    d=os.path.abspath(a[0]); goc=os.path.dirname(d); RA=d+'/ra'
    if l in('dem','loi'):
        N=nap(d); L=N.doan.LOI; tg=0; tc=0; print('vai    | giọng | chữ | ký tự = credit')
        for v in dict.fromkeys(x[0] for x in L):
            ds=[sach((x[3].get('tts') if len(x)>3 and x[3].get('tts') else x[1])) for x in L if x[0]==v]; k=blocks(ds); kt=sum(map(len,k)); c=sum(len(chu(x[1])) for x in L if x[0]==v); tc+=c; tg+=kt; print(f'{v:6} | {N.VAI[v]["ncc"]} – {N.VAI[v]["giong"]} | {c} | {kt}')
            if l=='loi':
                os.makedirs('giong',exist_ok=True)
                for i,b in enumerate(k): open(f'giong/{v}{"" if len(k)==1 else "-"+str(i+1)}.txt','w').write(b)
            if max(map(len,ds))>4000: print('   ! có câu dài quá 4.000 ký tự')
        s=sum(len(chu(x[1]))/(194 if x[0]=='KE' else 150)*60+x[2] for x in L); return print(f'TỔNG {tc} chữ, {tg} credit, dài chừng {s/60:.1f} phút')
    if l=='nhap':
        N=nap(d); os.makedirs('giong-nhap',exist_ok=True); lr=[]
        for v in dict.fromkeys(x[0] for x in N.doan.LOI): # nghỉ dài giữa các câu để dễ cắt
            ds=[sach(x[1]) for x in N.doan.LOI if x[0]==v]; f=f'giong-nhap/{v}.mp3'
            if os.path.exists(f+'.chu.json'): os.remove(f+'.chu.json')
            if not may_doc(ds,f): lam_ram(ds,f); lr.append(v)
        co='giong-nhap/KHONG-LOI.txt'; open(co,'w').write(' '.join(lr)) if lr else os.path.exists(co) and os.remove(co)
        if lr: print('MÁY CHƯA CÓ GIỌNG TIẾNG VIỆT: dùng tiếng ngân thay lời. Thêm giọng:','Settings > Time & language > Speech > Add voices > Vietnamese' if WIN else 'Cài đặt hệ thống > Trợ năng > Nội dung được đọc > Giọng nói hệ thống > tiếng Việt, Linh')
        l='chep'
    if l=='giong-vox': return ch([PY,HERE+'/giong_voxcpm2.py',*a])
    if l=='chep':
        f=[x for k in('giong','giong-nhap') for e in('mp3','wav','m4a') for x in sorted(glob.glob(f'{d}/{k}/*.{e}'))]; return py('chep',*f) if f else sys.exit('Chưa có file giọng trong giong/ hay giong-nhap/')
    if l in('thoai','moc','am'): return py(l,cwd=d)
    if l=='nen':
        ch([PY,'-c','import sys,nap,nen,nen_tap;nen.xuat(sys.argv[1:] or nen_tap.N,nen_tap.N,nap.GOC+"/nen")',*a[1:]],d); return
    if l=='xem':
        ts=a[1:]; jd=RA+'/dong.json'; ng=[d+'/doan.py',os.path.dirname(d)+'/tap.py']+glob.glob(d+'/giong*/*')
        if not os.path.exists(jd) or os.path.getmtime(jd)<max(os.path.getmtime(q) for q in ng if os.path.exists(q)): py('thoai',cwd=d)   # lời/giọng vừa đổi thì tính lại mốc
        if not ts: s=subprocess.run([PY,'-c','from moc import CAT;print(*[round(x+(y-x)*.62,2) for x,y in zip(CAT,CAT[1:])])'],cwd=d,env=dict(os.environ,PYTHONPATH=EN),capture_output=True,text=True); ts=s.stdout.split() or sys.exit(s.stderr[-900:])
        x=RA+'/xem'; shutil.rmtree(x,ignore_errors=True); py('khung',x+'.jsonl',*ts,cwd=d); ch(['node',EN+'/ket_xuat.mjs',x+'.jsonl',x,'4'],d,stdout=subprocess.DEVNULL); c=min(4,len(ts)) if len(ts)>2 else len(ts); i=0; ra=[]
        while i<len(ts): # tối đa 12 ảnh mỗi bảng
            n=min(12,len(ts)-i); o=f'{RA}/xem-{len(ra)+1}.jpg'; ch(['ffmpeg','-y','-v','error','-start_number',str(i),'-i',x+'/%04d.jpg','-vf',f'scale={1900//c}:-1,tile={c}x{-(-n//c)}','-frames:v','1','-q:v','3',o]); ra.append(o); print(o,'| giây:',' '.join(ts[i:i+n])); i+=n
        return
    if l in('dung','nhanh'):
        py('thoai',cwd=d); py('am',cwd=d); master(RA+'/mix.wav',RA+'/chot.wav'); nhap=json.load(open(RA+'/dong.json'))['nhap']
        if l=='nhanh':
            t=json.load(open(RA+'/dong.json'))['tong']; py('khung',RA+'/nhanh.jsonl','@10',cwd=d); ch(['node',EN+'/ket_xuat.mjs',RA+'/nhanh.jsonl',RA+'/nhanh','5'],d); o=d+'/Xem nhanh.mp4'
            ch(['ffmpeg','-y','-v','error','-framerate','10','-i',RA+'/nhanh/%04d.jpg','-i',RA+'/chot.wav','-vf','scale=960:-2','-c:v','libx264','-crf','24','-pix_fmt','yuv420p','-c:a','aac','-shortest',o]); shutil.rmtree(RA+'/nhanh'); os.remove(RA+'/nhanh.jsonl'); return print(o)
        py('khung',RA+'/full.jsonl',cwd=d); ch(['node',EN+'/ket_xuat.mjs',RA+'/full.jsonl',RA+'/hinh.mp4',a[1] if len(a)>1 else '5'],d); os.remove(RA+'/full.jsonl')
        for f in glob.glob(d+'/'+os.path.basename(d)+'*.mp4'): xoa(f)
        o=d+'/'+os.path.basename(d)+(' (giọng nháp)' if nhap else '')+'.mp4'; ghep1(RA+'/hinh.mp4',RA+'/chot.wav',o); print(o); l='soi'
    if l=='soi':
        f=sorted(glob.glob(d+'/'+os.path.basename(d)+'*.mp4')); return py('soi',f[0],cwd=d) if f else sys.exit('Chưa dựng đoạn này')
    sys.exit('Không có lệnh '+l+'\n'+__doc__)
main()

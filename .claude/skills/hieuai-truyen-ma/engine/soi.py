"""Tự soi bản dựng: số đo thật → ra/SOI.md. Chỉ nêu điều đo được; điều phải nghe/nhìn thì ghi 'cần người xem'."""
import subprocess,numpy as np,json,sys,os,re,difflib
from nap import doan,tap,VAI,RA,lay,DOAN
from moc import J,PD,T,CANH,CAT,TOI
from dien import moi
f=sys.argv[1]; w,h=320,180; run=lambda c:subprocess.run(c,capture_output=True)
v=np.frombuffer(run(['ffmpeg','-v','error','-i',f,'-vf',f'scale={w}:{h}','-pix_fmt','gray','-f','rawvideo','-']).stdout,np.uint8).reshape(-1,h,w).astype(np.float32)
d=np.abs(np.diff(v,axis=0)).mean((1,2)); loi=[]; o=[f'# Tự soi: {os.path.basename(f)}','']
o+=[f'- Dài {len(v)/30:.2f} giây, {len(v)} khung, {len(CANH)} góc máy, trung bình {len(v)/30/len(CANH):.1f} giây/góc']
toi=lambda t:any(a-.1<=t<=b+.1 for a,b in TOI) or t<.5 or t>J['tong']-1.6
for i,(a,b) in enumerate(zip(CAT,CAT[1:])):
    x=d[round(a*30):max(round(a*30)+1,round(b*30)-1)]; im=sum(1 for k,q in enumerate(x) if q<.03 and not toi(a+k/30))
    if b-a>5.6: loi.append(f'Góc máy {i+1} ({a:.1f}s) dài {b-a:.1f}s: nên chia nhỏ')
    if b-a<1.0: loi.append(f'Góc máy {i+1} ({a:.1f}s) chỉ {b-a:.1f}s: dễ giật')
    if im>8: loi.append(f'Góc máy {i+1} ({a:.1f}s) có {im} khung đứng yên')
    if len(x)>6 and np.sort(x)[-2]>14: loi.append(f'Góc máy {i+1} ({a:.1f}s): hình giật mạnh ở {a+(x.argmax()+1)/30:.2f}s (nếu không phải lúc ma hiện thì xem lại)')
ta=[(i,v[i].mean()/2.55) for i in range(len(v)) if not toi(i/30)]; tb=np.mean([b for _,b in ta]) if ta else 0; o+=[f'- Độ sáng trung bình {tb:.0f}/100 (mẫu: đêm 10–32, ngày ~60)']
for i,(a,b) in enumerate(zip(CAT,CAT[1:])):
    m=np.mean([v[k].mean()/2.55 for k in range(round(a*30),min(len(v),round(b*30))) if not toi(k/30)] or [99])
    if m<7: loi.append(f'Góc máy {i+1} ({a:.1f}s) quá tối ({m:.0f}/100): khó xem trên điện thoại')
# phụ đề so với năng lượng giọng
le=[]
for s in PD:
    x=np.array(J['env'][s['vai']]); th=.14*x.max(); a=int(max(0,s['bd']-.5)*60); r=[i for i in range(a,min(len(x),a+90)) if x[i]>th and (i==0 or x[max(0,i-6):i].max(initial=0)<=th*1.6)]; 
    if r: q=min(r,key=lambda i:abs(i/60-s['bd']))/60-s['bd']; le.append(abs(q)); abs(q)>.2 and loi.append(f'Phụ đề “{s["chu"][:28]}…” lệch giọng {q:+.2f}s')
    if len(s['chu'])>104: loi.append(f'Phụ đề quá dài ({len(s["chu"])} ký tự): “{s["chu"][:40]}…” – thêm dấu | để ngắt')
    if s['an']-s['hien']<.7: loi.append(f'Phụ đề “{s["chu"][:28]}” hiện chỉ {s["an"]-s["hien"]:.1f}s')
o+=[f'- Phụ đề: {len(PD)} dòng, lệch so với giọng nhiều nhất {max(le or [0]):.2f}s']
# môi: cùng nguồn âm nên chỉ kiểm đồng bộ
from scipy.io import wavfile
sr,g=wavfile.read(RA+'/gi_giong.wav'); g=g.mean(1); e=np.array([np.sqrt(np.mean(g[max(0,i*1600-800):i*1600+800]**2)+1e-12) for i in range(len(v))]); c=[]
for s in J['doan']:
    I=np.arange(round((s['bd']-.3)*30),round((s['kt']+.3)*30)); I=I[(I>8)&(I<len(v)-9)]; m=np.array([0 if moi(s['vai'],i/30)[0]=='thuong' else moi(s['vai'],i/30)[1] for i in I])
    if len(I)>12 and m.std()>0: c.append((max(range(-8,9),key=lambda L:np.corrcoef(m,e[I+L])[0,1])*33,np.corrcoef(m,e[I])[0,1]))
if c: o+=[f'- Môi theo độ to giọng: lệch lớn nhất {max(abs(a) for a,_ in c)} ms, tương quan {np.mean([b for _,b in c]):.2f} (chỉ đóng/mở, chưa theo từng âm)']
# âm lượng
s=run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128=peak=true:framelog=quiet','-f','null','-']).stderr.decode(); I=float(re.findall(r'I:\s+(-?[\d.]+)',s)[-1]); P=float(re.findall(r'Peak:\s+(-?[\d.]+)',s)[-1]); A=json.load(open(RA+'/am.json'))
o+=[f'- Độ to {I:.1f} LUFS, đỉnh {P:.1f} dBFS (đích −14 ± 0,5; đỉnh ≤ −1)',f'- Nhạc thấp hơn giọng {A["giong"]-A["nhac"]:.0f} dB, tiếng nền thấp hơn {A["giong"]-A["nen"]:.0f} dB (đích 14–20)']
if abs(I+14)>.6: loi.append(f'Độ to {I:.1f} LUFS, chưa đúng −14')
if P>-.9: loi.append(f'Đỉnh âm {P:.1f} dBFS, dễ rè')
if A['giong']-A['nhac']<12: loi.append('Nhạc có thể lấn giọng')
if A['giong']-A['nhac']>24: loi.append('Nhạc gần như không nghe thấy')
for a,b in J['khop']:
    if b<.9: loi.append(f'Giọng {a}: máy nghe khớp {b*100:.0f}% lời viết – nghe lại xem có đọc sai/thiếu chữ')
try: # nghe lại bản cuối, so với lời
    from chep import nghe
    if os.path.exists('giong-nhap/KHONG-LOI.txt') and J.get('vai_nhap'): raise ImportError('nhap khong loi')
    wv=RA+'/_soi.wav'; run(['ffmpeg','-y','-v','error','-i',f,'-ac','1','-ar','16000',wv]); W=[re.sub(r'\W','',x[0]).lower() for x in nghe(wv) if x[1]<max(k['kt'] for k in J['doan'])+.3]; os.remove(wv); K=[c.lower() for _,c,_,_ in J['tu']]; W=[x for x in W if x]
    sm=difflib.SequenceMatcher(None,K,W,autojunk=False); o+=[f'- Nghe lại bằng máy: khớp {sm.ratio()*100:.0f}% lời viết']; lk=[f'“{" ".join(K[a:b])}” → “{" ".join(W[c_:d_])}”' for op,a,b,c_,d_ in sm.get_opcodes() if op!='equal']; 
    if lk: o+=['- Chữ máy nghe khác (có thể đọc sai, có thể máy nghe nhầm – cần tai người): '+'; '.join(lk[:20])]
except ImportError: o+=['- Chưa nghe lại được bằng máy (giọng nháp không lời, hoặc chưa cài whisper)']
if J['nhap']: loi.insert(0,'Còn GIỌNG NHÁP của máy ở vai '+', '.join(J.get('vai_nhap',[]))+': chưa phải bản giao')
o+=['','## Cần sửa / xem lại']+(['- '+x for x in loi] or ['- Không thấy lỗi nào đo được'])+['','## Cần người nghe và nhìn','- Giọng có đúng vùng miền, đúng cảm xúc không; nhạc có hợp không','- Nhân vật cầm/chạm đồ vật có khớp không; nét mặt có đúng câu không']
open(RA+'/SOI.md','w').write('\n'.join(o)+'\n'); print('\n'.join(o))

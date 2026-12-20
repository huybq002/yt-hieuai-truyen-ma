"""Mốc thời gian lấy từ GIỌNG THẬT: phụ đề khớp năng lượng + tra mốc theo câu/chữ để cắt cảnh."""
import json,re,numpy as np
from nap import doan,VAI,RA,lay
J=json.load(open(RA+'/dong.json')); P=J['phude']; DO=J['doan']; FPS=30
PD=[]
for i,s in enumerate(P):
    b=s['bd']
    x=np.array(J['env'][s['vai']]); i0=int(b*60); th=.14*x.max()
    if x[i0]<th: r=np.where(x[i0:i0+150]>th)[0]; b=(i0+(r[0] if len(r) else 0))/60   # chữ rơi vào khoảng lặng → dời tới lúc giọng thật sự vang
    PD.append(dict(s,bd=b,ten=VAI[s['vai']]['ten']))
for i,s in enumerate(PD): nx=PD[i+1]['bd'] if i+1<len(PD) else J['tong']-.4; s['hien']=s['bd']-.05; s['an']=min(max(s['kt']+.5,s['bd']+1.1),nx-.07)
class M: # dùng trong doan.py: def moc(M) và def canh(M)
    tong=J['tong']; PD=PD; DO=DO
    @staticmethod
    def cau(dau,lan=0):
        """lúc bắt đầu dòng phụ đề mở đầu bằng `dau` (lan = lần xuất hiện thứ mấy, từ 0)"""
        r=[s['bd'] for s in PD if s['chu'].startswith(dau)]
        if len(r)<=lan: raise SystemExit(f'Không có dòng phụ đề nào bắt đầu bằng “{dau}”')
        return r[lan]
    @staticmethod
    def het(dau,lan=0):
        r=[DO[s['doan']]['kt'] if i+1==len(PD) or PD[i+1]['doan']!=s['doan'] else s['kt'] for i,s in enumerate(PD) if s['chu'].startswith(dau)]
        if len(r)<=lan: raise SystemExit(f'Không có dòng phụ đề nào bắt đầu bằng “{dau}”')
        return r[lan]
    @staticmethod
    def chu(c,sau=0):
        """lúc nói chữ `c`, tìm từ giây `sau`"""
        for v,a,b,_ in J['tu']:
            if a.lower()==c.lower() and b>=sau-.01: return b
        raise SystemExit(f'Không có chữ “{c}” sau giây {sau}')
T=doan.moc(M) if hasattr(doan,'moc') else {}
doan.T=T; doan.PD=PD
import dien; dien.ENV=J['env']; dien.PD=PD; dien.T=T
r=lambda x:round(x*FPS)/FPS
CANH=[]; amb,nh='im','mo'
for c in doan.canh(M):
    c=list(c)+[None]*(4-len(c)); amb=c[2] or amb; nh=c[3] or nh; CANH.append((r(c[0]),c[1],amb,nh))
CAT=[c[0] for c in CANH]+[J['tong']]
for a,b in zip(CAT,CAT[1:]):
    if b<=a: raise SystemExit(f'Mốc cảnh lộn xộn: {a:.2f} rồi {b:.2f}')
if CAT[0]!=0: raise SystemExit('Cảnh đầu phải bắt đầu ở giây 0')
MA=[dict(m) for m in (doan.ma(M) if hasattr(doan,'ma') else [])]   # [{'mo':giây mở mắt,'goi':giây ma cất tiếng,'toi':(từ,đến)}]
TOI=[m['toi'] for m in MA if m.get('toi')]+list(doan.toi(M) if hasattr(doan,'toi') else [])
if __name__=='__main__':
    for s in PD: print(f"{s['hien']:7.2f}–{s['an']:7.2f} {s['vai']:5} {s['chu']}")
    for i,(a,b) in enumerate(zip(CAT,CAT[1:])): print(f'cảnh {i+1:3} {a:7.2f}  dài {b-a:4.1f}s {CANH[i][2:]}'+('   ← DÀI QUÁ, chia góc máy' if b-a>5.6 else ''))

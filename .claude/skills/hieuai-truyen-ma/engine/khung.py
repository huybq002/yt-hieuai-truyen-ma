"""Ghép mỗi khung hình: góc máy → nền + SVG + phụ đề + tối đen → từng dòng JSON cho ket_xuat.mjs"""
import json,sys,os
from nap import tap,doan,RA,SKILL,GOC,lay
from moc import M,J,PD,T,CANH,CAT,TOI,FPS
from dien import *
from dien import em,cam
import nen as NEN
NGAY=set(NEN.NGAY)|set(lay('NEN_NGAY',())); MO,TAT=lay('MO_DEN',True),lay('TAT_DEN',True)
DPH=lg('dph',[(0,'#0A0D12',0),(.6,'#0A0D12',.5),(1,'#0A0D12',.62)])
CHU=list(doan.chu_man(M)) if hasattr(doan,'chu_man') else []   # [(từ,đến,[dòng…],y=190)] chữ nhỏ giữa trên: câu rào, "Ba năm sau"
def chuman(t):
    r=''
    for a,b,ds,*y in CHU:
        y0=y[0] if y else 190
        if a<=t<b: o=min(1,(t-a)/.6,(b-t)/.6); r+=f'<g opacity="{o:.2f}" text-anchor="middle" {canh.F} font-size="27" font-weight="500" fill="#F4EBD6" paint-order="stroke" stroke="#120B08" stroke-width="5" stroke-linejoin="round">'+''.join(f'<text x="960" y="{y0+i*40}">{d}</text>' for i,d in enumerate(ds))+'</g>'
    return r
def khung(t):
    i=max(k for k in range(len(CANH)) if CAT[k]<=t+1e-6); bg,(z,x,y),d,s,o=CANH[i][1](t,CAT[i],CAT[i+1]); den=0; tg=J['tong']
    if MO: den=max(den,1-em(t/.9))
    if TAT: den=max(den,em((t-(tg-1.5))/1.2))
    che=False
    for a,b in TOI:
        if a<=t<b: den=1; che=True
        elif b<=t<b+.6: den=max(den,1-em((t-b)/.6))
    ui=''
    for q in PD:
        if q['hien']<=t<q['an'] and not any(q['hien']<a<=t<b for a,b in TOI):   # tối đen thì phụ đề tắt theo
            al=min(1,(t-q['hien'])/.1+.2,(q['an']-t)/.09+.15); dg=canh.ngat(('“'+q['chu']+'”') if q['ten'] else q['chu'])
            ui=f'<rect x="0" y="860" width="1920" height="220" fill="url(#dph)" opacity="{.9*al if bg in NGAY else .45*al:.2f}"/><g opacity="{al:.2f}">{phude(dg,q["ten"])}</g>'
    return dict(bg=bg,nen2=o.get('nen2'),cam=cam(z,x,y,.18*nhieu(t,.07,1)),fg=f'<defs>{D}{d}</defs>{s}',tren=o.get('tren',''),phu=o.get('phu'),den=round(den,3),ui=f'<defs>{D}{DPH}</defs>'+('' if che else kenh('trai',vien=bg in NGAY))+ui+chuman(t))
def viet(f,ts):
    dung=set()
    with open(f,'w') as h:
        for t in ts: k=khung(t); dung.add(k['bg']); k['nen2'] and dung.add(k['nen2'][0]); h.write(json.dumps(k,ensure_ascii=False)+'\n')
    m={}
    for n in dung:
        q=next((x for x in (GOC+f'/nen/{n}.png',SKILL+f'/assets/nen/{n}.png') if os.path.exists(x)),None)
        if not q: sys.exit(f'Chưa có nền “{n}”: vẽ trong nen_tap.py rồi chạy lệnh nen')
        m[n]=q
    json.dump(m,open(f+'.nen','w')); return len(ts)
if __name__=='__main__':
    ts=[i/int(sys.argv[2][1:]) for i in range(int(J['tong']*int(sys.argv[2][1:])))] if sys.argv[2:] and sys.argv[2][0]=='@' else [float(x) for x in sys.argv[2:]] or [i/FPS for i in range(round(J['tong']*FPS))]; print(viet(sys.argv[1],ts),'khung')

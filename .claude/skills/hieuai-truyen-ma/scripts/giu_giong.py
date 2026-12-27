"""Giữ nguyên bản đọc cũ khi sửa kịch bản: tách giong/<VAI>.mp3 thành từng câu, cất làm "bản đã chọn".
Chạy TRƯỚC khi sửa lời (doan.py đọc kịch bản hiện hành), bằng Python giọng đọc:
  VIENEU_CHON=<thư mục> python giu_giong.py <thư mục đoạn> [<thư mục đoạn> …]
Sau khi sửa lời, chạy giong_vieneu.py với cùng VIENEU_CHON: chỉ câu mới được đọc, câu cũ giữ y nguyên. Rồi chep."""
import sys,os,re,json,difflib,subprocess,importlib.util
from pathlib import Path
import numpy as np, soundfile as sf
sys.path.insert(0,str(Path(__file__).resolve().parent))
from giong_vieneu import chon,GOC
chu=lambda s:re.findall(r'\w+',s,re.U)
def nap(d):
    """nạp doan.py + tap.py của một đoạn (mỗi đoạn một tiến trình riêng)"""
    sys.path[:0]=[str(d),str(d.parent),str(GOC)]
    sp=importlib.util.spec_from_file_location('doan',d/'doan.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    return m,__import__('tap')
def gio_chu(K,W):
    """giờ (bắt đầu, kết thúc) của từng chữ trong kịch bản, dò theo giờ máy nghe được"""
    nk=[k.lower() for k in K]; nw=[re.sub(r'\W','',w[0]).lower() for w in W]; G=[None]*len(K)
    for op,a,b,c,e in difflib.SequenceMatcher(None,nk,nw,autojunk=False).get_opcodes():
        if op=='equal':
            for i in range(b-a): G[a+i]=(W[c+i][1],W[c+i][2])
        elif b>a and e>c:
            t0,t1=W[c][1],W[e-1][2]; q=np.cumsum([0]+[len(x)+1 for x in K[a:b]])/sum(len(x)+1 for x in K[a:b])*(t1-t0)+t0
            for i in range(b-a): G[a+i]=(q[i],q[i+1])
    for i in range(len(G)):
        if G[i] is None: G[i]=(G[i-1][1],G[i-1][1]) if i else (0,0)
    return G
def mot_doan(d):
    if not os.environ.get('VIENEU_CHON'): sys.exit('Cần đặt biến VIENEU_CHON = thư mục cất bản đọc')
    Path(os.environ['VIENEU_CHON']).mkdir(parents=True,exist_ok=True)
    m,tap=nap(d); doc=getattr(tap,'DOC',{})
    def doc_(s):
        for a,b in doc.items(): s=re.sub(rf'(?<!\w){a}(?!\w)',b,s)
        return s
    for v in dict.fromkeys(x[0] for x in m.LOI):
        f=d/'giong'/f'{v}.mp3'
        if not f.exists(): continue
        ds=[x[1].replace('|',' ') for x in m.LOI if x[0]==v]
        x,sr=sf.read(f,dtype='float32'); G=gio_chu([c for s in ds for c in chu(s)],json.load(open(str(f)+'.chu.json')))
        im=np.abs(x)<6e-4; bien=np.flatnonzero(np.diff(np.concatenate([[0],im.astype(int),[0]])))
        lang=[(a,b) for a,b in zip(bien[::2],bien[1::2]) if b-a>.45*sr]
        moc=[]; i=0
        for s in ds[:-1]:
            i+=len(chu(s)); giua=(G[i-1][1]+G[i][0])/2*sr
            moc.append(min(lang,key=lambda r:0 if r[0]<=giua<=r[1] else min(abs(r[0]-giua),abs(r[1]-giua))))
        if len(set(moc))!=len(moc): sys.exit(f'{d.name} {v}: hai câu trùng một khoảng lặng, không tách được')
        for s,a,b in zip(ds,[0]+[b for _,b in moc],[a for a,_ in moc]+[len(x)]):
            y=x[a:b]; nz=np.flatnonzero(np.abs(y)>=6e-4); y=y[max(0,nz[0]-int(.02*sr)):nz[-1]+int(.06*sr)]
            giay=len(y)/sr; k=len(chu(s))
            if not .12*k<giay<.75*k+1.5: sys.exit(f'{d.name} {v}: tách lệch ở câu “{s}” ({giay:.1f} giây)')
            ra=chon(tap.VAI[v]['giong'],doc_(s))
            if not ra.exists(): sf.write(ra,y,sr)
        print(d.name,v,len(ds),'câu')
if __name__=='__main__':
    ds=[Path(a).resolve() for a in sys.argv[1:]]
    if len(ds)==1: mot_doan(ds[0])
    else:
        for d in ds: subprocess.run([sys.executable,__file__,str(d)],check=True)

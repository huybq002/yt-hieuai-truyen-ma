"""Tách bản kịch bản đã duyệt thành các đoạn đọc native. Không dùng giọng demo.
Chỉ ghi dữ liệu kế hoạch và các module LOI trong san-xuat/doan-*, chưa phải cảnh đã dựng.
Không ghi đè demo V3. Chạy lại được trước khi tạo giọng; sau khi có giong/ thì giữ nguyên.
"""
from pathlib import Path
import re,json,collections
HERE=Path(__file__).resolve().parent
SRC=HERE.parent.parent/'1. Truyện'/'kich-ban.md'
VAI={'Tư Lành':'LANH','Chị Hai Hạnh':'HANH','Anh Hai Được':'DUOC','Tư Thành':'THANH','Má Bảy':'MA','Dì Năm':'DI','Tía Bảy':'TIA','Ông Sáu':'SAU'}
def parse():
    scene=[]; part=0; nh='im lặng'; s=None
    for raw in SRC.read_text().splitlines():
        line=raw.strip()
        m=re.match(r'## Phần (\d+)\b',line)
        if m: part=int(m[1]); continue
        m=re.match(r'\[CẢNH (\d+) \| (\d+):(\d+)\] (.+)',line)
        if m:
            s=dict(id=int(m[1]),p=part,t=int(m[2])*60+int(m[3]),hinh=m[4],nhac=nh,sfx=[],loi=[])
            scene.append(s); continue
        m=re.match(r'\[NHẠC\] (.+)',line)
        if m:
            nh=m[1]
            if s:s['nhac']=nh
            continue
        if not s:continue
        m=re.match(r'\[SFX\] (.+)',line)
        if m:s['sfx'].append(m[1]);continue
        m=re.match(r'\[KỂ\] (.+)',line)
        if m:s['loi'].append(dict(vai='KE',chu=m[1],sac_thai='kể'));continue
        m=re.match(r'\[THOẠI \| (.+?) \| giọng: (.+?)\] (.+)',line)
        if m:s['loi'].append(dict(vai=VAI[m[1]],chu=m[3],sac_thai=m[2]));continue
        if line.startswith(('[KỂ','[THOẠI','[CẢNH','[SFX','[NHẠC')):raise ValueError(line)
    assert [x['id'] for x in scene]==list(range(1,126))
    for i,s in enumerate(scene):s['kt_du_kien']=scene[i+1]['t'] if i+1<len(scene) else 2100
    return scene
def chia(ss):
    # 2–4 cảnh, gần 50 s/đoạn, không qua ranh giới phần. Giữ đoạn móc riêng.
    out=[]; cur=[]
    for s in ss:
        if cur and (s['p']!=cur[0]['p'] or s['kt_du_kien']-cur[0]['t']>70 or (cur[0]['id']==1 and s['id']==4)):
            out.append(cur);cur=[]
        cur.append(s)
        if s['kt_du_kien']-cur[0]['t']>=45 and cur[0]['id']!=1:out.append(cur);cur=[]
    if cur:out.append(cur)
    return out
def cau(loi):
    # Nguyên văn, giữ từng dòng và thông tin sắc thái. Khoảng nghỉ được đạo diễn chỉnh sau khi nghe.
    return [(x['vai'],x['chu'],.20 if x['vai']=='KE' else .28) for x in loi]
def main():
    ss=parse(); chunks=chia(ss)
    meta=[]
    for i,grp in enumerate(chunks,1):
        d=HERE/f'doan-{i:02}';d.mkdir(exist_ok=True)
        flat=[l for s in grp for l in s['loi']]
        # Mỗi module đọc chuẩn LOI; không có canh giả khi chưa soạn hình.
        lines=cau(flat)
        if i==1:
            lines=[(v,w.replace('đứng yên như tượng. Cái','đứng yên như tượng.|Cái').replace('bàn tay đó. Không','bàn tay đó.|Không'),g) for v,w,g in lines]
        if i==2:
            lines=[(v,w.replace('gạo. Bờ','gạo.|Bờ').replace('tôi. Rồi chị','tôi.|Rồi chị').replace('ngoại. Mỗi','ngoại.|Mỗi').replace('giỏ. Chị','giỏ.|Chị'),g) for v,w,g in lines]
        out='"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""\nLOI = '+repr(lines)+'\nMO_DEN=False; TAT_DEN=False; DUOI=.6\n'
        if i==1:out+='from mo_dau import canh,tieng,ma,chu_man,AMB_THEM\n'
        if i==2:out+='from hoi_tuong import canh,tieng,ma\n'
        f=d/'doan.py'
        if not (d/'giong').exists():f.write_text(out,encoding='utf8')
        elif f.read_text()!=out:raise SystemExit(f'Đã có giọng: không đổi lời {d}')
        m=dict(doan=i,phan=grp[0]['p'],bd_du_kien=grp[0]['t'],kt_du_kien=grp[-1]['kt_du_kien'],canh=[s['id'] for s in grp],loi=len(flat),vai=dict(collections.Counter(l['vai'] for l in flat)))
        meta.append(m)
    orig=[l['chu'] for s in ss for l in s['loi']]
    actual=[l['chu'] for grp in chunks for s in grp for l in s['loi']]
    assert orig==actual
    (HERE/'manifest.json').write_text(json.dumps(dict(tieu_de='Cái bóng trên khăn tang',fps=30,rong=1920,cao=1080,thoi_luong_du_kien=2100,doan=meta,canh=ss),ensure_ascii=False,indent=2)+'\n')
    print(len(ss),'cảnh;',len(meta),'đoạn;',len(orig),'dòng lời;',sum(len(x.split()) for x in orig),'đơn vị cách trắng; kiểm nguyên văn OK')
if __name__=='__main__':main()

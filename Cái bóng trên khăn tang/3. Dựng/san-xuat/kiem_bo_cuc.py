"""Kiểm không lỗi SVG/thiếu đạo cụ ở 429 bố cục; KHÔNG thay việc xem ảnh/thử từng góc."""
from pathlib import Path
import sys,ast,xml.etree.ElementTree as ET
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parents[2]/'.claude/skills/hieuai-truyen-ma/engine'))
import tap,dao_dien_tang as d
def main():
    count=0;err=[]
    for n,rows in sorted(d.DATA.items()):
        a=ast.parse((P/f'doan-{n:02d}'/'doan.py').read_text());loi=ast.literal_eval(a.body[1].value)
        assert len(rows)==len(loi),(n,len(rows),len(loi))
        for i,row in enumerate(rows):
            mode,roles,props,fx=row.split('|')
            fn=d.scene(mode,roles.split(),[] if props=='none' else props.split(),loi[i][0],i)
            for t in (0,2.5,4.99):
                try:ET.fromstring('<svg xmlns="http://www.w3.org/2000/svg">'+fn(t,0,5)+'</svg>')
                except Exception as e:err.append((n,i+1,t,str(e)))
            count+=1
    print('Bố cục:',count,'lỗi tạo SVG:',len(err))
    for e in err:print(e)
    if err:raise SystemExit(1)
if __name__=='__main__':main()

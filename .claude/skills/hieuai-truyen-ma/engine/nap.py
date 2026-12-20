"""Nạp tap.py + doan.py của đoạn đang dựng (thư mục hiện hành = thư mục đoạn)."""
import sys,os,importlib
DOAN=os.getcwd(); GOC=os.path.dirname(DOAN); SKILL=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); RA=DOAN+'/ra'
os.makedirs(RA,exist_ok=True)
for q in (GOC,DOAN):
    if q not in sys.path: sys.path.insert(0,q)
import canh
tap=importlib.import_module('tap'); canh.TAP=tap.TEN; canh.KENH=getattr(tap,'KENH',canh.KENH)
doan=importlib.import_module('doan'); VAI=tap.VAI
for d in doan.LOI:
    if d[0] not in VAI: sys.exit(f'Vai {d[0]} chưa khai trong tap.py')
def lay(ten,md=None): return getattr(doan,ten,getattr(tap,ten,md))

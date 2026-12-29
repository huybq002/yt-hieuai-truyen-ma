#!/usr/bin/env python3
"""Soát "Bảng giữ người nghe" của một tập:  python soat_truyen.py "<thư mục tập>"
Bảng nằm trong 1. Truyện/00-dan-y.md. Câu chép trong bảng phải có thật trong lời kể, đúng thứ tự, đúng chỗ.
Thoát 0: đạt. 1: còn lỗi. 2: tập chưa có bảng (tập làm trước khi có luật này)."""
import sys, os, re, glob, unicodedata

TIEU_DE = '## Bảng giữ người nghe'
# hàng: (bắt buộc, cài trong khoảng %, trả trong khoảng %, cài→trả cách nhau ít nhất %, nhiều nhất %)
LUAT = {
    'Luật ở câu đầu':        (True,  (0, 3),   (0, 45),   0,  100),
    'Móc chưa lộ đáp án':    (True,  (0, 3),   (15, 100), 0,  100),
    'Đếm ngược theo được':   (True,  (0, 22),  (55, 100), 30, 100),
    'Vật chứng':             (True,  (0, 45),  (50, 100), 20, 100),
    'Sự thật về người kể':   (True,  (0, 45),  (50, 80),  15, 100),
    'Ma như người thường':   (False, (0, 100), (0, 100),  0,  100),
    'Bình yên giả':          (False, (0, 100), (0, 100),  0,  12),
    'Báo động giả hóa thật': (False, (0, 100), (0, 100),  0,  6),
    'Người kể bị dồn':       (False, (20, 80), (0, 100),  0,  100),
    'Kết giả rồi dồn chứng': (False, (60, 90), (60, 100), 1,  30),
    'Câu cuối cho người xem': (False, (0, 15), (95, 100), 0,  100),
}
BO_TOI_DA = 3


def gon(s):
    return ' '.join(re.findall(r'\w+', unicodedata.normalize('NFC', s).lower()))


def loi_ke(thu_muc):
    """Mọi câu [KỂ] / [THOẠI] của kịch bản, theo thứ tự phần."""
    so = lambda f: [int(x) if x.isdigit() else x for x in re.split(r'(\d+)', os.path.basename(f))]
    ra = []
    for f in sorted(glob.glob(glob.escape(thu_muc) + '/*.md'), key=so):
        for d in open(f, encoding='utf-8-sig'):
            m = re.match(r'\s*\[\s*(KỂ|THOẠI)[^\]]*\]\s*(.+)', unicodedata.normalize('NFC', d))
            if m:
                ra.append(m[2].strip())
    return ra


def main(tap):
    truyen = os.path.join(tap, '1. Truyện')
    dan_y = os.path.join(truyen, '00-dan-y.md')
    van = unicodedata.normalize('NFC', open(dan_y, encoding='utf-8-sig').read()) if os.path.exists(dan_y) else ''
    if TIEU_DE not in van:
        print(f'Chưa có mục "{TIEU_DE[3:]}" trong 1. Truyện/00-dan-y.md (xem references/viet-truyen.md, mục 3).')
        return 2
    hang = {}
    for d in van.split(TIEU_DE, 1)[1].split('\n## ')[0].split('\n'):
        o = [x.strip() for x in d.strip().strip('|').split('|')]
        if d.strip().startswith('|') and o[0] in LUAT:
            hang[o[0]] = (o + ['', ''])[1:3]
    cau = loi_ke(truyen)
    ca = gon(' '.join(cau))
    if not ca:
        print('Chưa thấy dòng [KỂ] hay [THOẠI] nào trong 1. Truyện/.')
        return 1
    ca = f' {ca} '
    loi, bo = [], []
    for ten, (bat_buoc, k_cai, k_tra, it, nhieu) in LUAT.items():
        cai, tra = (x.strip(' "“”') for x in hang.get(ten, ['', '']))
        if cai.lower().startswith('không dùng'):
            if bat_buoc:
                loi.append(f'{ten}: hàng bắt buộc, không được bỏ.')
            elif ':' not in cai or len(cai.split(':', 1)[1].strip()) < 8:
                loi.append(f'{ten}: bỏ thì phải ghi lý do, dạng "không dùng: …".')
            else:
                bo.append(ten)
            continue
        if not cai or not tra:
            loi.append(f'{ten}: chưa điền đủ câu cài và câu trả.')
            continue
        a = ca.find(f' {gon(cai)} ')
        if a < 0:
            loi.append(f'{ten}: câu cài không có trong kịch bản: “{cai}”')
            continue
        b = ca.find(f' {gon(tra)} ', a + len(gon(cai)))
        if b < 0:
            loi.append(f'{ten}: câu trả không có sau câu cài: “{tra}”')
            continue
        pa, pb = 100 * a / len(ca), 100 * b / len(ca)
        print(f'  {ten:24} cài {pa:3.0f}%  →  trả {pb:3.0f}%')
        if not k_cai[0] <= pa <= k_cai[1]:
            loi.append(f'{ten}: câu cài ở {pa:.0f}%, phải trong {k_cai[0]}–{k_cai[1]}%.')
        if not k_tra[0] <= pb <= k_tra[1]:
            loi.append(f'{ten}: câu trả ở {pb:.0f}%, phải trong {k_tra[0]}–{k_tra[1]}%.')
        if not it <= pb - pa <= nhieu:
            loi.append(f'{ten}: cài và trả cách nhau {pb - pa:.0f}%, phải trong {it}–{nhieu}%.')
    if len(bo) > BO_TOI_DA:
        loi.append(f'Bỏ {len(bo)} hàng, chỉ được bỏ tối đa {BO_TOI_DA}.')
    soi = [c for c in cau if re.search(r'đầu tiên|lần thứ|lần đầu|chưa bao giờ|chưa từng', c, re.I)]
    if soi:
        print('Đọc lại các câu này xem có chỏi nhau không (máy không tự biết):')
        for c in soi:
            print('   -', c)
    if loi:
        print('CẦN SỬA:')
        for x in loi:
            print('  !', x)
        return 1
    print('Bảng giữ người nghe: đạt.')
    return 0


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(os.path.abspath(sys.argv[1])))

#!/usr/bin/env python3
"""Lấy phụ đề công khai của video YouTube -> thư mục đầu ra (txt có mốc giờ + json).
Dùng:  python3 tools/lay_phu_de.py <thư mục ra> <id hoặc url> [id hoặc url ...]
Cần:   pip install youtube-transcript-api
Chỉ đọc phụ đề công khai; không cookie, không đăng nhập."""
import sys, os, re, json
from youtube_transcript_api import YouTubeTranscriptApi

def vid(s):
    m = re.search(r'(?:v=|youtu\.be/|shorts/)([\w-]{11})', s)
    return m.group(1) if m else s

def main():
    if len(sys.argv) < 3: sys.exit(__doc__)
    ra = sys.argv[1]; os.makedirs(ra, exist_ok=True)
    api = YouTubeTranscriptApi()
    for a in sys.argv[2:]:
        v = vid(a)
        try:
            ds = api.list(v)
            try: t = ds.find_transcript(['vi'])
            except Exception: t = next(iter(ds))
            seg = t.fetch()
        except Exception as e:
            print(f'{v}: LỖI {type(e).__name__}: {str(e)[:300]}'); continue
        rows = [dict(t=round(s.start, 2), d=round(s.duration, 2), text=s.text) for s in seg]
        json.dump(dict(id=v, lang=t.language_code, auto=t.is_generated, segs=rows),
                  open(f'{ra}/{v}.json', 'w', encoding='utf8'), ensure_ascii=False)
        with open(f'{ra}/{v}.txt', 'w', encoding='utf8') as f:
            for r in rows: f.write(f"[{int(r['t']//60):02d}:{int(r['t']%60):02d}] {r['text']}\n")
        n = sum(len(r['text'].split()) for r in rows)
        print(f"{v}: {len(rows)} dòng, {n} chữ, ngôn ngữ {t.language_code}{' (tự động)' if t.is_generated else ''}")
main()

"""Cân toàn bộ tiếng phụ theo giọng ở cửa sổ 0,5 giây. Không tạo giọng.
Dùng stem gốc từ engine/am.py; giữ nguyên stereo và nhạc gốc của repo.
"""
from pathlib import Path
import sys,json,numpy as np
from scipy.io import wavfile
from scipy.ndimage import minimum_filter1d,uniform_filter1d
p=Path(sys.argv[1]); names=['giong','nhac','nen','sfx']
sr,x=wavfile.read(p/'gi_giong.wav'); assert sr==48000
xs=[]
for n in names:
    rate,z=wavfile.read(p/f'gi_{n}.wav'); assert rate==sr and z.shape==x.shape
    z=z.astype(float)/(np.iinfo(z.dtype).max if z.dtype.kind in 'iu' else 1)
    xs.append(z)
v=xs[0]; bed=sum(xs[1:]); win=sr//2
def db(a):return 10*np.log10(np.mean(a*a)+1e-15)
g=[];idx=[]; before=[]
for a in range(0,len(v),win):
    j=slice(a,a+win); dv,dbed=db(v[j]),db(bed[j]); idx.append(a+win/2)
    if dv>-32:
        before.append(dv-dbed);g.append(min(1,10**((dv-dbed-15.8)/20)))
    else:g.append(1)
# Neighbor minimum keeps gain transitions conservative; then interpolate smoothly.
gg=minimum_filter1d(np.array(g),3,mode='nearest')
gain=np.interp(np.arange(len(v)),idx,gg)
out=bed*gain[:,None] if bed.ndim==2 else bed*gain
after=[db(v[a:a+win])-db(out[a:a+win]) for a in range(0,len(v),win) if db(v[a:a+win])>-32]
wavfile.write(p/'mix-duck.wav',sr,(v+out).astype(np.float32))
r=dict(windows=len(after),min_before=round(min(before),2),min_after=round(min(after),2))
(p/'mix-duck.json').write_text(json.dumps(r,ensure_ascii=False));print(r)

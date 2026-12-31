"""Offline stem mixer. Never modify input stems or voice timing; fail closed on faulty inputs."""
from pathlib import Path
import argparse,json
import numpy as np
from scipy.io import wavfile
from scipy.ndimage import minimum_filter1d
from pedalboard import Pedalboard, HighpassFilter, LowpassFilter, PeakFilter, Compressor
SR=48000
def read(p):
    sr,x=wavfile.read(p)
    if sr!=SR or x.ndim!=2 or x.shape[1]!=2:raise ValueError(f'Need stereo 48kHz: {p}')
    if x.dtype.kind=='i':x=x.astype(np.float32)/np.iinfo(x.dtype).max
    x=x.astype(np.float32)
    if not np.isfinite(x).all():raise ValueError(f'Invalid sample: {p}')
    return x
def effect(x,plugins):
    y=Pedalboard(plugins)(np.ascontiguousarray(x.T),SR).T
    if x.shape!=y.shape:raise ValueError('Stem timing changed')
    return y
def db(x):return float(10*np.log10(np.mean(np.square(x,dtype=np.float64))+1e-15))
def main(p):
    names=['giong','nhac','nen','sfx']
    stems=[read(p/f'gi_{n}.wav') for n in names]
    if len({x.shape for x in stems})!=1:raise ValueError('Stem lengths differ')
    voice,music,amb,fx=stems
    # Preserve existing original score and room design. Make speech band less crowded.
    music=effect(music,[HighpassFilter(cutoff_frequency_hz=48),PeakFilter(cutoff_frequency_hz=2200,gain_db=-3,q=0.8)])
    amb=effect(amb,[HighpassFilter(cutoff_frequency_hz=85),PeakFilter(cutoff_frequency_hz=1800,gain_db=-2.5,q=0.85)])
    fx=effect(fx,[HighpassFilter(cutoff_frequency_hz=42),Compressor(threshold_db=-18,ratio=2,attack_ms=20,release_ms=180)])
    bed=music+amb+fx
    # Aggregate duck; neighboring 0.5s windows reserve headroom for smooth transitions.
    win=SR//2; idx=[]; gs=[]; before=[]
    for a in range(0,len(voice),win):
        b=min(a+win,len(voice)); dv,ds=db(voice[a:b]),db(bed[a:b]);idx.append((a+b)/2)
        if dv>-32:
            before.append(dv-ds);gs.append(min(1.,10**((dv-ds-16.5)/20)))
        else:gs.append(1.)
    smooth=minimum_filter1d(np.array(gs),size=3,mode='nearest')
    gain=np.interp(np.arange(len(voice)),idx,smooth).astype(np.float32)
    bed*=gain[:,None]
    after=[db(voice[a:a+win])-db(bed[a:a+win]) for a in range(0,len(voice),win) if db(voice[a:a+win])>-32]
    if not after or min(after)<14:raise ValueError('Voice dominance failed')
    out=voice+bed
    peak=float(np.max(np.abs(out))); scale=min(1.,.89/max(peak,1e-8));out*=scale
    wavfile.write(p/'mix-v4.wav',SR,out.astype(np.float32))
    report=dict(sample_rate=SR,samples=len(out),seconds=len(out)/SR,voice_windows=len(after),min_before_db=round(min(before),2),min_after_db=round(min(after),2),peak_dbfs=round(20*np.log10(max(peak*scale,1e-8)),2),mix_scale=scale,mastered=False)
    (p/'mix-v4.json').write_text(json.dumps(report,indent=2));print(json.dumps(report))
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('ra',type=Path);main(a.parse_args().ra)

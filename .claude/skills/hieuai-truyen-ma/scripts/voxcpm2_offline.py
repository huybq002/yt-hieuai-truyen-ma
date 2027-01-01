"""Offline VoxCPM2 Q8 demo, pinned ggml-org weights and llama.cpp release.
Run outside network namespace with --manifest/--output/--runtime/--model/--projector.
Never calls the network during synthesis; exits when isolation cannot be proven.
"""
import argparse, errno, hashlib, json, os, socket, subprocess, sys, wave
from pathlib import Path
MODEL_SHA='b09cd3afab454f23922632fd474aa0d5d667e128e8bf36e81e77ec7e71fac64b'
PROJ_SHA='2d0be367461d11e12a8544487491936a8f1d61d70d5313bb25dd50a4693be2ee'
def digest(path):
    with open(path,'rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
def guard():
    inner=os.readlink('/proc/self/ns/net')
    assert os.environ.get('OUTER_NETNS') and inner!=os.environ['OUTER_NETNS'],'No isolated network namespace'
    iface={x.split(':')[0].strip() for x in Path('/proc/net/dev').read_text().splitlines()[2:] if ':' in x}
    assert iface=={'lo'},f'Unexpected network devices: {iface}'
    assert len(Path('/proc/net/route').read_text().splitlines())<=1,'IPv4 route present'
    with socket.socket() as s:
        s.settimeout(.5)
        code=s.connect_ex(('192.0.2.1',443))
    assert code in (errno.ENETUNREACH,errno.EHOSTUNREACH,errno.EPERM,errno.EACCES),f'Network probe returned {code}'
    print('OFFLINE VERIFIED',inner,'loopback only, no route, egress errno',code,flush=True)
def main():
    p=argparse.ArgumentParser();p.add_argument('--manifest',required=True,type=Path);p.add_argument('--output',required=True,type=Path);p.add_argument('--runtime',required=True,type=Path);p.add_argument('--model',required=True,type=Path);p.add_argument('--projector',required=True,type=Path);p.add_argument('--threads',type=int,default=6);p.add_argument('--inner',action='store_true');p.add_argument('--only',type=int);p.add_argument('--reference',type=Path);p.add_argument('--reference-sha');p.add_argument('--seed',type=int,default=42)
    a=p.parse_args()
    if not a.inner:
        if a.reference and (not a.reference_sha or digest(a.reference)!=a.reference_sha): raise SystemExit('Reference missing or SHA mismatch')
        for path,sha in [(a.model,MODEL_SHA),(a.projector,PROJ_SHA)]:
            if not path.is_file() or digest(path)!=sha: raise SystemExit(f'Model missing or checksum mismatch: {path}')
        a.output.mkdir(exist_ok=True,parents=True);home=a.output.resolve()/'offline-home';home.mkdir(exist_ok=True)
        command=['unshare','--user','--map-root-user','--net','--','env','-i','PATH=/usr/bin:/bin',f'HOME={home}',f'OUTER_NETNS={os.readlink("/proc/self/ns/net")}',f'LD_LIBRARY_PATH={a.runtime.resolve().parent}','LC_ALL=C.UTF-8','HF_HUB_OFFLINE=1','TRANSFORMERS_OFFLINE=1','HF_HUB_DISABLE_TELEMETRY=1',sys.executable,str(Path(__file__).resolve()),*sys.argv[1:],'--inner']
        raise SystemExit(subprocess.call(command))
    guard()
    beats=json.loads(a.manifest.read_text(encoding='utf8'));a.output.mkdir(exist_ok=True,parents=True)
    ref=a.reference.resolve() if a.reference else a.output/'vox-01.wav'
    if a.reference:
        with wave.open(str(ref)) as f:
            if f.getnchannels()!=1 or f.getnframes()/f.getframerate()<5: raise SystemExit('Reference must be a clean mono WAV of at least 5 seconds')
    for i,b in enumerate(beats):
        j=i+1
        if a.only is not None and j!=a.only:continue
        output=a.output/f'vox-{j:02d}.wav'
        if output.exists(): continue
        if (i or a.reference) and not ref.exists():raise SystemExit('First synthetic anchor missing; generate beat 1 first.')
        prompt=f'({b["style"]}){b["text"]}'
        cmd=[str(a.runtime.resolve()),'-m',str(a.model.resolve()),'-mm',str(a.projector.resolve()),'-p',prompt,'-o',str(output.resolve()),'-t',str(a.threads),'-tb',str(a.threads),'-ngl','0','--no-mmproj-offload','-c','2048','-s',str(a.seed+j),'--temp','1.0','-n','160']
        if i or a.reference:cmd.extend(['--tts-speaker-file',str(ref.resolve())])
        print('Synthesizing VoxCPM2 beat',j,flush=True)
        with (a.output/f'vox-{j:02d}.log').open('w',encoding='utf8') as log:
            subprocess.run(cmd,check=True,stdout=log,stderr=subprocess.STDOUT)
        with wave.open(str(output)) as f:
            assert f.getframerate()==48000 and f.getnframes()>4800
            print('VoxCPM2 beat',j,'duration',f.getnframes()/f.getframerate(),flush=True)
if __name__=='__main__':main()

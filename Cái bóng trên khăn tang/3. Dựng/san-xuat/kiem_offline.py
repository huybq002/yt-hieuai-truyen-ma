"""Fail closed before importing VieNeu/Whisper. Do not run the model on failure."""
import os,sys,socket,errno,runpy
from pathlib import Path
outer=os.environ.get('OUTER_NETNS')
inner=os.readlink('/proc/self/ns/net')
if not outer or inner==outer:raise SystemExit('Không có vùng mạng cách ly')
dev=Path('/proc/net/dev').read_text().splitlines()[2:]
interfaces={line.split(':',1)[0].strip() for line in dev if ':' in line}
if interfaces != {'lo'}:raise SystemExit(f'Giao diện ngoài loopback: {interfaces}')
route=Path('/proc/net/route').read_text().splitlines()
if len(route)>1:raise SystemExit('Vẫn có đường mạng IPv4')
# TEST-NET: địa chỉ tài liệu, không phải một dịch vụ thực. Chỉ kiểm đường mạng.
with socket.socket() as s:
    s.settimeout(.5)
    code=s.connect_ex(('192.0.2.1',443))
if code not in (errno.ENETUNREACH,errno.EHOSTUNREACH,errno.EPERM,errno.EACCES):raise SystemExit(f'Không xác nhận chặn kết nối: {code}')
print('OFFLINE VERIFIED',inner,'interfaces=lo','egress_errno=',code,flush=True)
if len(sys.argv)==1:return_ = None
else:
    target=Path(sys.argv[1]).resolve();sys.argv=sys.argv[1:];sys.path.insert(0,str(target.parent))
    # Tắt telemetry qua API của runtime bên trong vùng đã cách ly.
    try:
        import onnxruntime
        onnxruntime.disable_telemetry_events()
    except ImportError:pass
    runpy.run_path(str(target),run_name='__main__')

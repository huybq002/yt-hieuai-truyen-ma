"""Nạp đúng VieNeu v3 Turbo và codec đã tải, chỉ từ đường dẫn local."""
import os
from pathlib import Path
def mo_hinh():
    if os.environ.get('HF_HUB_OFFLINE')!='1' or not os.environ.get('OUTER_NETNS') or os.readlink('/proc/self/ns/net')==os.environ['OUTER_NETNS']:
        raise SystemExit('Bắt buộc dùng chay_offline.sh, không nạp model trong tiến trình có mạng')
    kho=Path(os.environ['VIENEU_DIR'])
    a=kho/'VieNeu-TTS-v3-Turbo'; b=kho/'MOSS-Audio-Tokenizer-Nano-ONNX'
    if not a.is_dir() or not b.is_dir():raise SystemExit('Thiếu mô hình local')
    from vieneu import Vieneu
    from vieneu._v3_turbo_engine import onnx_runtime_lite as o
    def fetch(repo,files,sub):
        base=a if 'VieNeu' in repo else b
        out=base/sub if sub else base
        if not out.is_dir():raise FileNotFoundError(out)
        return out
    o.OnnxV3LiteEngine._fetch=staticmethod(fetch)
    return Vieneu(backbone_repo=str(a))

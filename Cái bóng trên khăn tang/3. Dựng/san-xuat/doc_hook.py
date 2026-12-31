"""Thu câu hỏi dẫn truyện bằng chính preset Thiện Minh, trong vùng cách ly."""
import argparse,sys
from pathlib import Path
import numpy as np,soundfile as sf
from mo_hinh_offline import mo_hinh
SK=Path(__file__).resolve().parents[3]/'.claude/skills/hieuai-truyen-ma'
sys.path.insert(0,str(SK/'scripts'))
from giong_vieneu import cat_lang
p=argparse.ArgumentParser()
p.add_argument('output');p.add_argument('question');a=p.parse_args()
assert a.question.strip().endswith('?')
tts=mo_hinh()
y=cat_lang(np.asarray(tts.infer(text=a.question,voice=tts.get_preset_voice('Thiện Minh')),dtype=np.float32),tts.sample_rate)
assert np.isfinite(y).all()
sf.write(a.output,y,tts.sample_rate)
print('Hook voice',len(y)/tts.sample_rate,flush=True)

"""Dò giờ từng chữ của file giọng → <file>.chu.json. Dùng mlx_whisper (Mac chip M) hoặc faster_whisper."""
import sys,json,os,subprocess
def nghe(f):
    try:
        import mlx_whisper
        r=mlx_whisper.transcribe(f,path_or_hf_repo='mlx-community/whisper-large-v3-turbo',language='vi',temperature=0.0,condition_on_previous_text=False,word_timestamps=True)
        return [(x['word'].strip(),round(float(x['start']),2),round(float(x['end']),2),round(float(x['probability']),2)) for s in r['segments'] for x in s['words']]
    except ImportError:
        from faster_whisper import WhisperModel
        g,_=WhisperModel('turbo',device='cpu',compute_type='int8').transcribe(f,language='vi',word_timestamps=True,condition_on_previous_text=False)
        return [(x.word.strip(),round(x.start,2),round(x.end,2),round(x.probability,2)) for s in g for x in s.words]
if __name__=='__main__':
    for f in sys.argv[1:]:
        j=f+'.chu.json'
        # file quá ngắn (< 2,5 giây) whisper hay bịa chữ: giữ giờ chia đều theo kịch bản; git chép lại không giữ giờ sửa file
        if os.path.exists(j) and (os.path.getmtime(j)>os.path.getmtime(f) or float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout or 9)<2.5): continue
        w=nghe(f); json.dump(w,open(j,'w'),ensure_ascii=False); print(os.path.basename(f),'|',' '.join(a if p>=.6 else f'{a}(?)' for a,_,_,p in w))

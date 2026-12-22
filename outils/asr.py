import sys,json
from faster_whisper import WhisperModel
m=WhisperModel("small",device="cpu",compute_type="int8")
out={}
for i in range(1,9):
    segs,_=m.transcribe(f"c{i}.mp4",language="fr",word_timestamps=True,vad_filter=False)
    out[i]=[]
    for s in segs:
        out[i].append([round(s.start,2),round(s.end,2),s.text.strip(),[[round(w.start,2),round(w.end,2),w.word] for w in s.words]])
        print(i,round(s.start,2),round(s.end,2),s.text.strip(),flush=True)
json.dump(out,open("asr.json","w"),ensure_ascii=False)

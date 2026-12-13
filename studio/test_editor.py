"""Regression checks for alignment, pause protection and source-only edits."""
import json
import tempfile
import wave
from pathlib import Path
import numpy as np
from editor import analyze, timeline, conform, save, ff, probe

words = [dict(text=t,start=s,end=e) for t,s,e in [
    ('Saya',0.1,.38), ('eh',.5,.65), ('tidak',.8,1.1), ('setuju.',1.14,1.55),
    ('Itu',2.7,2.91), ('itu',2.93,3.2), ('opini.',3.3,3.7)]]
silence = np.zeros(64000)
flags = analyze(words)
assert {f[0] for f in flags} >= {'filler?', 'repeat or emphasis?', 'pause'}
cuts, remapped = timeline(words, [], silence, 4)
assert len(cuts)==2 and len(remapped)==7
assert len(timeline(words, [], silence+.1, 4)[0])==1
assert [w['source_index'] for w in timeline(words, [[4,6],[0,3]],silence,4)[1]]==[4,5,6,0,1,2,3]
try:
    timeline(words, [[0,3],[3,5]], silence,4)
except ValueError:
    pass
else:
    raise AssertionError('Duplicate range accepted')
with tempfile.TemporaryDirectory() as tmp:
    job=Path(tmp)
    ff('-f','lavfi','-i','testsrc2=size=320x240:rate=30:duration=4',
       '-f','lavfi','-i','sine=440:duration=4:sample_rate=48000',
       '-c:v','libx264','-c:a','pcm_s16le',job/'normalized.mkv')
    with wave.open(str(job/'speech.wav'),'wb') as wav:
        wav.setparams((1,2,16000,0,'NONE',''))
        wav.writeframes(bytes(128000))
    plan=dict(words=words,keep=[[0,0],[2,6]],assets=[],music=True,zoom=True,
              editorial_notes=['Remove isolated eh, preserve negation'])
    save(job/'review.json',plan)
    save(job/'transcript.json',words)
    conform(job)
    edited=json.loads((job/'words.json').read_text())
    assert [w['text'] for w in edited]==['Saya','tidak','setuju.','Itu','itu','opini.']
    assert all(a['end']<=b['start'] for a,b in zip(edited,edited[1:]))
    edits=json.loads((job/'design.json').read_text())['edits']
    assert len(edits)==3
    assert set(json.loads((job/'social.json').read_text()))=={'Reels','TikTok','YouTube Shorts'}
    from process import frames
    assert sum(1 for _ in frames(job/'cut.mkv'))==sum(e['end']-e['start'] for e in edits)
    print('PASS synchronized ranges, no duplicated words, emphasis, negation and captions')

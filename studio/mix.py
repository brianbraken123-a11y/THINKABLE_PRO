"""Locally synthesized bed with speech ducking and soft transition ticks."""
import wave
import numpy as np


def score(path, design, words, frames):
    rate=48000
    hits={s['at'] for s in design['shots']} | {e['at'] for e in design['edits']}
    chords=[(146.83,220,277.18,369.99),(123.47,185,220,293.66),
            (98,146.83,246.94,329.63),(110,164.81,246.94,277.18)]
    with wave.open(str(path),'wb') as out:
        out.setparams((1,2,rate,0,'NONE',''))
        gain=.4
        active=np.zeros(frames,dtype=bool)
        for w in words:
            active[max(0,int(w['start']*30)-5):int(w['end']*30)+7]=True
        for i in range(frames):
            t=(np.arange(1600)+i*1600)/rate
            chord=chords[(i//90)%4]
            u=t%3
            pad=sum(np.sin(2*np.pi*f*u) for f in chord)*np.minimum(1,u*5)*np.minimum(1,(3-u)*3)
            next_gain=gain+(.35-gain)*.55 if active[i] else gain+(1-gain)*.075
            signal=.008*pad*np.linspace(gain,next_gain,1600)
            gain=next_gain
            for f in range(max(0,i-8),i+1):
                if f in hits:
                    d=t-f/30
                    signal+=.023*np.sin(2*np.pi*(640*d+370*d*d))*np.exp(-24*d)*np.minimum(1,d*280)
            signal*=np.minimum(1,(frames/30-t)*2)
            out.writeframes((signal*32767).astype('<i2').tobytes())

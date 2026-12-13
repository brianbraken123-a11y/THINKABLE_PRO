"""Measure residual delay against the input recording on non-silent segments."""
import subprocess
import sys
import numpy as np
from process import probe


def samples(path, start, length):
    return np.frombuffer(subprocess.check_output([
        'ffmpeg', '-nostdin', '-v', 'error', '-ss', str(start), '-i', str(path),
        '-t', str(length), '-vn', '-ar', '8000', '-ac', '1', '-f', 'f32le', '-'
    ]), dtype=np.float32)


def check(source, output):
    duration = float(probe(output)[0]['duration'])
    results = []
    for start in np.unique(np.linspace(0, max(0, duration-3), 3)):
        a,b = [samples(path, start, 3) for path in (source,output)]
        length = min(len(a),len(b))
        if length<800 or np.std(a)<.001:
            continue
        a,b = a[:length],b[:length]
        scores = np.correlate(np.pad(b,1600),a,'valid')
        lag = (int(scores.argmax())-1600)/8
        similarity = float(scores.max()/(np.linalg.norm(a)*np.linalg.norm(b)+1e-8))
        results.append((lag,round(similarity,3)))
        if similarity>.55 and abs(lag)>33.34:
            raise ValueError(f'Audio lag {lag} ms exceeds one frame')
    return results


if __name__=='__main__':
    print(check(*sys.argv[1:]))

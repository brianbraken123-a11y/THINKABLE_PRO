"""Measure a single job, including its subprocesses. RSS counts shared pages per process."""
import json,psutil,shutil,subprocess,sys,time
start=time.monotonic()
free=shutil.disk_usage('.').free
peak=storage=0
p=subprocess.Popen(sys.argv[2:])
proc=psutil.Process(p.pid)
while p.poll() is None:
    rss=0
    try:
        for child in [proc]+proc.children(recursive=True):
            try:rss+=child.memory_info().rss
            except psutil.Error:pass
    except psutil.Error:pass
    peak=max(peak,rss)
    storage=max(storage,free-shutil.disk_usage('.').free)
    time.sleep(.25)
stats=dict(seconds=round(time.monotonic()-start,2),peakRSSMiB=round(peak/1048576,1),peakDiskDeltaMiB=round(storage/1048576,1),exit=p.returncode)
with open(sys.argv[1],'w') as f: json.dump(stats,f)
print(stats)
sys.exit(p.returncode)

import re
ROLES=('hook','problem','reveal','benefit','cta')
# rate %, pitch Hz, volume %, pause ms
PRESETS=((13,10,5,155),(4,-2,0,160),(9,8,5,145),(6,2,0,160),(3,5,2,160))
def plan(data):
    text=data['script'].strip()
    parts=[s.strip() for s in text.splitlines() if s.strip()]
    if len(parts)==1:parts=re.split(r'(?<=[.!?])\s+',text)
    if len(parts)>5:parts=parts[:3]+[' '.join(parts[3:-1]),parts[-1]]
    mood={'ceria':1,'santai':.4,'tegas':.75}.get(data.get('emotion'),.85)
    speed=max(.85,min(1.18,float(data.get('speed',1))))
    for i,line in enumerate(parts):
        k=0 if not i else 4 if i==len(parts)-1 else i
        if len(parts)<5 and k not in (0,4):
            if re.search(r'\b(ini|kenalin|coba|namanya)\b',line,re.I):k=2
            elif re.search(r'\b(sering|bingung|susah|capek)\b',line,re.I):k=1
        r,h,v,p=PRESETS[k]
        yield dict(role=ROLES[k],text=line,rate=round(100*(speed-1)+r*mood),
                   pitch=round(h*mood+float(data.get('pitch',0))),
                   volume=round(v*mood+float(data.get('energy',0))),
                   pause=int(data.get('pause',p)))

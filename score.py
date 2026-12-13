import numpy as np,wave
sr=48000
t=np.arange(sr*15)/sr
a=np.zeros((len(t),2))
rng=np.random.default_rng(43)
def add(start,dur,fn,pan=0):
 i=int(sr*start); x=t[:min(int(sr*dur),len(t)-i)]
 a[i:i+len(x)]+= (fn(x)*np.minimum(1,x*400)*np.minimum(1,(dur-x)*12))[:,None]*[1-pan,1+pan]
s=lambda x:np.sin(2*np.pi*x)
for k in range(30):
 b=k/2
 root=[55,41.203,49,36.71,55][k//6]
 if k%6 in (0,3,4) or k==26:
  add(b,.48,lambda x:.62*s(48*x-2.5*np.exp(-45*x))*np.exp(-10*x))
  add(b,.68,lambda x:.29*(s(root*x)+.28*s(2*root*x))*np.exp(-3*x))
 if k<27:
  add(b+.25,.14,lambda x:.06*np.diff(rng.normal(size=len(x)+1))*np.exp(-44*x),.3*(-1)**k)
 for j in range(2 if 6<=k<25 else 1):
  f=[440,659.25,880,523.25,392,587.33,659.25,1046.5][(k*2+j)%8]
  add(b+j/4,1.65,lambda x:.135*(s(f*x)+.32*s(2.002*f*x))*np.exp(-5*x),.45*(-1)**(k+j))
 for f in [220,329.63,392 if k<26 else 440]:
  if k%6==0 or k==26:add(b,3,lambda x:.053*(s(f*x)+s((f+1.2)*x))*np.sin(x*1.047),.2)
for b in [1,3,6,10,13]:
 add(b-.55,.75,lambda x:.24*np.convolve(rng.normal(size=len(x)),np.ones(12)/12,'same')*np.exp(-((x-.49)*7)**2))
 add(b,.9,lambda x:.26*s(95*x-65*x*x/2)*np.exp(-5*x))
a*=np.minimum(1,(15-t)*2)[:,None]
with wave.open('public/audio/pulse.wav','wb') as w:
 w.setparams((2,2,sr,0,'NONE','')); w.writeframes((np.tanh(a)*28000).astype('<i2').tobytes())

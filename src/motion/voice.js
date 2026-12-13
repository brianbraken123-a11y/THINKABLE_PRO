export function voiceCuts(beats,cues,n){
 if(cues?.length===5){
  const a=[0,...cues.slice(1).map(c=>c.frame)];
  if(a.every((x,i)=>x<n && (!i||x-a[i-1]>=15)))return a;
 }
 return beats||[0,96,Math.round(n*.43),Math.round(n*.68),n-116];
}
export function duck(words,f){
 const ms=f*1000/30;
 let gain=.30;
 for(const w of words){
  if(w.startMs>ms+160)break;
  const gap=Math.max((w.startMs-ms)/160,(ms-w.endMs)/420,0);
  gain=Math.min(gain,.115+.185*Math.min(1,gap));
 }
 return gain;
}

import React from 'react';
import {AbsoluteFill,staticFile,useCurrentFrame} from 'remotion';
import {Audio} from '@remotion/media';
import {Type} from '../typography/Type';
import {Orbit} from '../components/Orbit';
import {Web} from '../templates/Web';
import {Iris} from '../transitions/Iris';
import {ease,pop} from '../motion';
const lime='#caff38',ink='#0b0916';
export function Demo({brand='THINKABLE.PRO',cta='START A PROJECT'}){
const f=useCurrentFrame(),i=[90,180,300,390].filter(n=>f>=n).length,t=f-[0,90,180,300,390][i];
return <AbsoluteFill style={{fontFamily:'Space Grotesk Variable',background:i===3?lime:'radial-gradient(ellipse at '+(50+38*Math.sin(f*.028))+'% 48%, '+(i===2?'#7968ff':'#37268b')+', '+ink+' 71%)',color:i===3?ink:'white',overflow:'hidden'}}>
<Audio src={staticFile('audio/pulse.wav')}/>
{!i&&<><Orbit f={f} y={620} size={890} scale={1.2+.55*(1-ease(f,32))+.9*ease(f-78,22)}/>
<Type f={t+4} y={928} size={280}>TURN</Type><Type f={t-19} y={1170} size={302} color={lime}>IDEAS</Type></>}
{i===1&&<><div style={{position:'absolute',inset:0,backgroundImage:'radial-gradient(#ffffff50 2px,transparent 3px)',backgroundSize:'60px 60px',backgroundPosition:t+'px '+t*2+'px'}}/>
<Type f={t} size={343} y={255}>INTO</Type>
<Orbit f={f+t*.6} y={1060} size={1230} scale={1.04+1.3*(1-ease(t,46))-.36*ease(t-63,28)}/>
</>}
{i===2&&<><Web f={t}/><Type f={t-7} y={1530} size={154}>DIGITAL</Type></>}
{i===3&&<>{Array.from({length:20},(_,j)=><div key={j} style={{position:'absolute',left:185,top:590,width:710,height:710,border:'8px solid '+ink,borderRadius:40+310*ease(t-27-j,42),rotate:(j*7+t*1.7)+'deg',scale:pop(t-j)*(.23+j*.054)*(1+2*ease(t-74,24))}}/>)}
<div style={{position:'absolute',top:829,background:ink,width:'100%',height:225,scale:'1 '+pop(t-12)}}/><Type f={t-16} y={873} size={143} color="white">EXPERIENCES</Type></>}
{i===4&&<><Orbit f={f} size={560} y={664} scale={pop(t)}/><Type f={t-3} y={940} size={Math.min(122,1460/brand.length)}>{brand}</Type>
<div style={{position:'absolute',top:1210,alignSelf:'center',background:lime,color:ink,fontWeight:700,fontSize:43,padding:'26px 48px',borderRadius:90,scale:pop(t-16)}}>{cta}　↗</div></>}
{[150,1730].map((top,j)=><div key={top} style={{position:'absolute',top,left:74,right:74,display:'flex',justifyContent:'space-between',fontSize:28,letterSpacing:2,fontWeight:600}}><span>{j?['CONCEPT','FORM','INTERFACE','MOTION','CONTACT'][i]:brand}</span><span>{j?'0'+(i+1)+'　/　05':'✳'}</span></div>)}
<div style={{position:'absolute',left:74,top:1700,height:4,width:932*f/449,background:i===3?ink:lime}}/>
{[90,180,300,390].map((n,j)=><Iris key={n} f={f-n} color={j%2?'#7056ff':lime}/>)}
</AbsoluteFill>}

import React from 'react';
import {AbsoluteFill,Img,Sequence,staticFile,useCurrentFrame,useVideoConfig} from 'remotion';
import {Video,Audio} from '@remotion/media';
import {ease,pop,ramp} from '../motion';
import {Type} from '../typography/Type';
import {Iris} from '../transitions/Iris';

export function Affiliate({brand='PRODUK',cta='CEK PRODUK',photo,clip,cutaway,voice,music,captions=[],trim=0}){
 const f=useCurrentFrame(),{durationInFrames:n}=useVideoConfig();
 const cuts=[0,96,Math.round(n*.43),Math.round(n*.68),n-116];
 const scene=cuts.filter(x=>x<=f).length-1,t=f-cuts[scene];
 const duration=(cuts[scene+1]??n)-cuts[scene],p=t/duration;
 const accent='#caff38',night='#100d20',light=scene===2;
 const full={width:'100%',height:'100%',objectFit:'cover',filter:'contrast(1.035)'};
 const idx=captions.findIndex(w=>w.startMs<=f*1000/30&&w.endMs>f*1000/30);
 const first=idx-idx%3;
 const scale=[1.48-.5*ease(t,74),.9+.15*p,1.22-.23*p,.91+.15*ease(t,52),.82+.14*pop(t)][scene];
 const tilt=[0,18-31*p,0,-14+20*p,0][scene];
 const showPhoto=photo&&(!clip||![1,3].includes(scene));
 return <AbsoluteFill style={{fontFamily:'Space Grotesk Variable',background:light?accent:'radial-gradient(circle at '+(30+40*p)+'% 45%,#6146b8,'+night+' 70%)',color:light?night:'white',overflow:'hidden'}}>
 {Array.from({length:7},(_,i)=><div key={i} style={{position:'absolute',top:530,left:130,width:820,height:740,border:'3px solid '+(light?'#16072b50':'#ddd7ff45'),borderRadius:180+140*p,rotate:(f*.19+i*8)+'deg',scale:1+i*.065}}/>)}
 {clip&&<Video src={staticFile(clip)} trimBefore={trim} muted={!!voice} style={{...full,opacity:showPhoto?0:1}}/>}
 {showPhoto&&<div style={{position:'absolute',inset:'23% 12% 32%',transform:'perspective(1600px) rotateY('+tilt+'deg) scale('+scale+')',clipPath:'inset(0 0 '+(scene===1?100*(1-ease(t,21)):0)+'% round 36px)'}}><Img src={staticFile(photo)} style={{width:'100%',height:'100%',objectFit:'contain'}}/></div>}
 {cutaway&&<Sequence from={cuts[2]} durationInFrames={cuts[3]-cuts[2]}><Video muted src={staticFile(cutaway)} style={full}/></Sequence>}
 <AbsoluteFill style={{background:'linear-gradient(#080514aa,transparent 26%,transparent 62%,#080514cc)'}}/>
 <div style={{position:'absolute',top:144,left:80,color:'white',letterSpacing:5,fontSize:28}}>AFILIASI　/　0{scene+1}</div>
 <Type f={t+3} y={244} size={Math.min(152,960/brand.length)} color="white">{brand}</Type>
 {idx>=0&&<div style={{position:'absolute',top:1300,alignSelf:'center',maxWidth:860,padding:'16px 30px',fontSize:64,fontWeight:700,textAlign:'center',background:night,color:'white',borderRadius:22,overflowWrap:'anywhere'}}>{captions.slice(first,first+3).map((w,i)=><span key={i} style={{color:i+first===idx?accent:'white'}}>{w.text} </span>)}</div>}
 {scene===4&&<div style={{position:'absolute',top:1510,alignSelf:'center',scale:pop(t-5),background:accent,borderRadius:80,color:night,fontSize:Math.min(52,780/cta.length),fontWeight:700,padding:'30px 48px'}}>{cta} ↗</div>}
 {cuts.slice(1).map(c=><Iris key={c} f={f-c} color={accent}/>)}
 <Audio loop src={staticFile(music||'audio/pulse.wav')} volume={((voice||clip) ? 0.16 : 0.7)*ramp(n-f,30)}/>
 {voice&&<Audio src={staticFile(voice)}/>}
 </AbsoluteFill>
}

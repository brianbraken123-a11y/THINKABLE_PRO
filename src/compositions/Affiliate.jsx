import {duck,voiceCuts} from '../motion/voice';
import {Spoken} from '../typography/Spoken';
import React from 'react';
import {AbsoluteFill,Img,Sequence,staticFile,useCurrentFrame,useVideoConfig} from 'remotion';
import {Video,Audio} from '@remotion/media';
import {ease,pop,ramp} from '../motion';
import {Type} from '../typography/Type';
import {Iris} from '../transitions/Iris';

export function Affiliate({brand='PRODUK',cta='CEK PRODUK',photo,photos=[],clip,cutaway,voice,music,captions=[],trim=0,beats,cues}){
 const f=useCurrentFrame(),{durationInFrames:n}=useVideoConfig();
 const cuts=voiceCuts(beats,cues,n);
 const scene=cuts.filter(x=>x<=f).length-1,t=f-cuts[scene];
 const duration=(cuts[scene+1]??n)-cuts[scene],p=t/duration;
 const accent='#caff38',night='#100d20',light=scene===2;
 const full={width:'100%',height:'100%',objectFit:'cover',filter:'contrast(1.035)'};
 const idx=captions.findIndex((w,i)=>w.startMs<=f*1000/30&&Math.min(w.endMs+110,captions[i+1]?.startMs??Infinity)>f*1000/30);
 const word=captions[idx],age=word?f-word.startMs*.03:0;
 const hit=word?Math.sin(Math.PI*ramp(age,Math.max(3,Math.min(9,(word.endMs-word.startMs)*.03))))*(word.stress||0):0;
 const shift=scene===3?225*ease(t,30)*(1-ease(t-70,40)):scene===2?-70*p:0;
 const scale=[1.48-.5*ease(t,74),.9+.15*p,1.22-.23*p,.96+.48*ease(t,35),.82+.14*pop(t)][scene];
 const tilt=[0,18-31*p,0,-14+20*p,0][scene];
 const scenePhoto=photos[scene] || photo;
 const showPhoto=scenePhoto&&(!clip||![1,3].includes(scene));
 return <AbsoluteFill style={{fontFamily:'Space Grotesk Variable',background:light?accent:'radial-gradient(circle at '+(30+40*p)+'% 45%,#6146b8,'+night+' 70%)',color:light?night:'white',overflow:'hidden'}}>
 {Array.from({length:7},(_,i)=><div key={i} style={{position:'absolute',top:530,left:130,width:820,height:740,border:'3px solid '+(light?'#16072b50':'#ddd7ff45'),borderRadius:180+140*p,translate:(-shift*.5)+'px 0',rotate:(f*.19+i*8+hit*3)+'deg',scale:1+i*.065+.06*hit}}/>)}
 {clip&&<Video src={staticFile(clip)} trimBefore={trim} muted={!!voice} style={{...full,opacity:showPhoto?0:1}}/>}
 {showPhoto&&<div style={{position:'absolute',inset:'23% 12% 32%',transform:'perspective(1600px) translateX('+shift+'px) rotateY('+tilt+'deg) scale('+(scale+.022*hit)+')',clipPath:scene===0?'circle('+(22+60*ease(t,40))+'% at 52% 46%)':'inset(0 0 '+(scene===1?100*(1-ease(t,21)):0)+'% round 36px)'}}><Img src={staticFile(scenePhoto)} style={{width:'100%',height:'100%',objectFit:'contain'}}/></div>}
 {cutaway&&<Sequence from={cuts[2]} durationInFrames={cuts[3]-cuts[2]}><Video muted src={staticFile(cutaway)} style={full}/></Sequence>}
 <AbsoluteFill style={{background:'linear-gradient(#080514aa,transparent 26%,transparent 62%,#080514cc)'}}/>
 <div style={{position:'absolute',top:144,left:80,color:'white',letterSpacing:5,fontSize:28}}>AFILIASI　/　0{scene+1}</div>
 {(scene===0||scene===1||scene===4)&&<Type key={scene} f={t+3} y={222} size={Math.min(140,960/brand.length)} color="white">{brand}</Type>}
 <Spoken words={captions} idx={idx} f={f} accent={accent}/>
 {scene===4&&<div style={{position:'absolute',top:1510,alignSelf:'center',scale:pop(t-5),background:accent,borderRadius:80,color:night,fontSize:Math.min(52,780/cta.length),fontWeight:700,padding:'30px 48px'}}>{cta} <svg viewBox="0 0 40 40" width="0.8em" height="0.8em"><path d="M5 35L35 5M6 5H35V34" fill="none" stroke="currentColor" strokeWidth="5"/></svg></div>}
 {cuts.slice(2,3).map(c=><Iris key={c} f={f-c} color={accent}/>)}
 <Audio loop src={staticFile(music||'audio/pulse.wav')} volume={frame=>(voice&&captions.length?duck(captions,frame):voice||clip?.length ? 0.16 : 0.7)*ramp(n-frame,30)}/>
 <Sequence from={cuts[1]} durationInFrames={17}><Audio src={staticFile('audio/pulse.wav')} trimBefore={85} volume={.24}/></Sequence>
 {voice&&<Audio src={staticFile(voice)}/>}
 </AbsoluteFill>
}

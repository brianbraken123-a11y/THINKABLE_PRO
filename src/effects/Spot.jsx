import React from 'react';
import {AbsoluteFill,Img,staticFile,useCurrentFrame,Sequence} from 'remotion';
import {Video,Audio} from '@remotion/media';
import {pop,ease} from '../motion';
import {Type} from '../typography/Type';
export function Spot({brand='STUDIO',cta='EXPLORE',photo,clip,cutaway,voice,music,captions=[],trim=0}){
 const f=useCurrentFrame(),ms=f*1000/30;
 const media={width:'100%',height:'100%',objectFit:'cover',filter:'contrast(1.07) saturate(1.1)'};
 const index=captions.findIndex(w=>w.startMs<=ms&&ms<w.endMs);
 const start=Math.floor(index/3)*3;
 const angle=22*Math.sin(f*.022),speed=1-ease(f,17);
 return <AbsoluteFill style={{background:'radial-gradient(circle,#5743bb,#100c22 72%)',fontFamily:'Space Grotesk Variable',color:'white'}}>
 {clip&&<Video src={staticFile(clip)} trimBefore={trim} muted={!!voice} style={media}/>}
 {cutaway&&<Sequence from={180} durationInFrames={120}><Video muted src={staticFile(cutaway)} style={media}/></Sequence>}
 {photo&&<div style={{position:'absolute',inset:clip?'32% 8% 32% 52%':'20% 10%',transformStyle:'preserve-3d',transform:'perspective(1800px) rotateY('+angle+'deg) scale('+pop(f)*(.94+.06*Math.sin(f*.04))+')'}}>
 <Img src={staticFile(photo)} style={{width:'100%',height:'100%',objectFit:'contain',transform:'translateZ(32px)',filter:speed>.01?'blur('+speed*14+'px)':'none'}}/></div>}
 <Type f={f} y={204} size={Math.min(136,1250/brand.length)}>{brand}</Type>
 {index>=0&&<div style={{position:'absolute',top:1340,alignSelf:'center',maxWidth:880,padding:20,fontSize:64,fontWeight:700,textAlign:'center',background:'#080616c9',borderRadius:20,overflowWrap:'anywhere'}}>{captions.slice(start,start+3).map((w,i)=><span key={i} style={{color:i+start===index?'#caff38':'white'}}>{w.text} </span>)}</div>}
 <div style={{position:'absolute',top:1550,alignSelf:'center',scale:pop(f-385),background:'#caff38',borderRadius:80,color:'black',fontSize:44,fontWeight:700,padding:30}}>{cta} ↗</div>
 <Audio src={staticFile(music||'audio/pulse.wav')} volume={(voice||clip)?0.18:0.8}/>
 {voice&&<Audio src={staticFile(voice)}/>}
 </AbsoluteFill>
}

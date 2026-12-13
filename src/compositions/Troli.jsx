import React from 'react';
import {AbsoluteFill,Img,Sequence,staticFile,useCurrentFrame,useVideoConfig} from 'remotion';
import {Audio} from '@remotion/media';
import {Spoken} from '../typography/Spoken';
import {Type} from '../typography/Type';
import {ease,pop,ramp} from '../motion';
import {duck,voiceCuts} from '../motion/voice';
export function Troli({captions=[],voice,photo,cues,beats}){
 const f=useCurrentFrame(),{durationInFrames:n}=useVideoConfig();
 const cuts=voiceCuts(beats,cues,n);
 const word=s=>Math.round(captions.find(w=>w.text.toLowerCase()===s)?.startMs*.03)||n;
 const times=[...cuts.slice(0,4),word('kotak'),word('handuk'),cuts[4],word('ukur')];
 const i=times.filter(x=>f>=x).length-1,t=f-times[i];
 const idx=captions.findIndex((w,j)=>w.startMs<=f*1000/30&&Math.min(w.endMs+85,captions[j+1]?.startMs??Infinity)>f*1000/30);
 const cream='#fff4dd',green='#0c4439',orange='#ffab78',light=[0,2,6,7].includes(i);
 const ink=light?green:cream;
 const detail=i>=3&&i<=5;
 const pos=(top,left=0)=>({position:'absolute',top,left});
 const title=['Kok penuh lagi?','Barang kecil','Rak troli','Pensil & buku','Kotak kecil','Handuk','Suka ide ini?','Ukur dulu'][i];
 const zoom=detail?1.68: i===0?1.15-.25*ease(t,75):i===1?1.5:.91+.05*Math.sin(t/40);
 const offset=detail? 407-434*ease(f-times[4],22)-412*ease(f-times[5],21):0;
 const x=i===1?175-310*ease(t,100):i===2?800*(1-ease(t,22)):0;
 return <AbsoluteFill style={{fontFamily:'Space Grotesk Variable',overflow:'hidden',color:ink,background:light?'linear-gradient(155deg,#fff9ed,#ffe2bf)':'linear-gradient(150deg,#092d2b,#1c6551)'}}>
 <div style={{...pos(154,87),width:900,borderBottom:'2px solid',paddingBottom:16,display:'flex',justifyContent:'space-between',fontSize:28,fontWeight:600,letterSpacing:4}}><span>IDE MENATA</span><span>RUMAH  /  01</span></div>
 <Type f={t+7} key={i} y={249} size={i===2?169:115} color={ink}>{title}</Type>
 <div style={{...pos(461,79),width:922,height:775,overflow:'hidden',borderRadius:i===0?'440px 440px 60px 60px':'60px',background:light?green:'#ffe1ba',clipPath:i===0?'circle('+(30+50*ease(t,26))+'% at 50% 50%)':undefined}}>
 <div style={{...pos(32,-70),color:light?'#39735b':'#ffc68f',fontWeight:700,fontSize:665,letterSpacing:-52,lineHeight:1,translate:(-t*.55)+'px 0'}}>{detail?'0'+(i-2):'•••'}</div>
 <div style={{...pos(706,125),height:58,width:680,background:'radial-gradient(ellipse,#0005,transparent 67%)'}}/>
 {photo&&<Img src={staticFile(photo)} style={{...pos(12+offset,211+x),height:750,transform:'scale('+zoom+') rotate('+(i===0?9-9*ease(t,44):0)+'deg)'}}/>}
 {detail&&<div style={{...pos(610,56),borderRadius:100,background:green,color:cream,fontWeight:700,padding:'18px 40px',fontSize:52,scale:pop(t-2)}}>{['Atas','Tengah','Bawah'][i-3]}</div>}
 {i===7&&<svg width="922" height="775" style={pos(0)}><path d="M138 53v662M116 53h44M116 715h44M784 53v662M762 53h44M762 715h44" stroke={orange} strokeWidth="6" fill="none" strokeDasharray={700} strokeDashoffset={700*(1-ease(t,34))}/></svg>}
 </div>
 <Spoken words={captions} idx={idx} f={f} accent={orange}/>
 {i===7&&<div style={{...pos(1515,184),width:712,background:green,color:cream,borderRadius:90,padding:'24px 0',fontSize:47,fontWeight:700,textAlign:'center',scale:pop(t-44)}}>CEK DETAIL PRODUK  ›</div>}
 <div style={{...pos(1688),textAlign:'center',width:'100%',fontSize:28,letterSpacing:3}}>ILUSTRASI AI  /  CONTOH PENATAAN</div>
 <div style={{...pos(1750,86),height:5,width:905*f/n,background:ink}}/>
 {voice&&<Audio src={staticFile(voice)}/>}
 <Audio loop src={staticFile('audio/pulse.wav')} volume={frame=>duck(captions,frame)*ramp(n-frame,28)}/>
 {times.slice(2,6).map((c,j)=><Sequence key={j} from={c} durationInFrames={12}><Audio src={staticFile('audio/pulse.wav')} trimBefore={j===0?85:8+j*15} volume={.16}/></Sequence>)}
 </AbsoluteFill>
}

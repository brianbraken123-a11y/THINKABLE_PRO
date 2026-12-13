import React from 'react';
import {Orbit} from '../components/Orbit';
import {pop,ease} from '../motion';
export function Web({f}){
 const k=pop(f),p=f/120;
 return <div style={{position:'absolute',top:315,left:90,width:900,height:1170,background:'#f1f0fd',borderRadius:38,color:'#120f23',transform:'perspective(2200px) translateY('+(1-k)*1400+'px) rotateY('+(20-34*p)+'deg) rotateX('+(10-17*p)+'deg) rotate('+(8*p-5)+'deg) scale('+(.89+.055*Math.sin(p*3.14))+')',boxShadow:'0 16px #8a81c4,0 50px 130px #09051b'}}>
 <div style={{margin:40,fontSize:30}}>● ● ●　　　　　orbit.studio　　　　　☰</div>
 <div style={{borderTop:'2px solid',paddingLeft:35,fontSize:243,letterSpacing:'-.1em',fontWeight:700,translate:'0 '+(-60*p)+'px'}}>Orbit®</div>
 <Orbit f={f+180} size={970} y={665-95*p} scale={.5+.5*ease(f,30)} light/>
 <div style={{position:'absolute',bottom:56,left:42,fontSize:37,lineHeight:1.08}}>Objects in<br/>motion.　 / 01</div>
 <div style={{position:'absolute',right:0,bottom:110,background:'#c7ff35',padding:'32px 52px',borderRadius:80,fontSize:42,scale:pop(f-22),translate:'0 '+(-100*p)+'px'}}>Explore　↗</div>
 <svg width="110" height="130" style={{position:'absolute',right:30,bottom:40+100*p,translate:(1-ease(f-40,37))*380+'px 0',scale:1-.23*Math.sin(Math.PI*ease(f-77,24))}}><path d="M8 7L95 72L55 74L32 111Z" stroke="white" strokeWidth="6"/></svg>
 </div>
}

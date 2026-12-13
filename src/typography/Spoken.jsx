import React from 'react';
import {pop} from '../motion';
export function Spoken({words,idx,f,accent}){
 const w=words[idx];
 if(!w)return null;
 const group=w.group==null?words.slice(idx-idx%3,idx-idx%3+3):words.filter(x=>x.group===w.group);
 const age=f-w.startMs*.03;
 return <div style={{position:'absolute',top:1290,alignSelf:'center',maxWidth:865,padding:'17px 30px',fontSize:63,fontWeight:700,letterSpacing:-1,textAlign:'center',background:'#0a0919ed',color:'white',borderRadius:24,overflowWrap:'anywhere'}}>
 {group.map((x,i)=><React.Fragment key={i}><span style={{display:'inline-block',maxWidth:'100%',color:w===x?accent:'white',translate:w===x?'0 '+(-10*(x.stress||.5)*Math.sin(Math.PI*Math.min(1,age/10)))+'px':'0',scale:w===x?1+.09*(x.stress||.5)*pop(age):1}}>{x.text}</span>{' '}</React.Fragment>)}</div>
}

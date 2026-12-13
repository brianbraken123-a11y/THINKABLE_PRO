import React from 'react';
import {AbsoluteFill,Img,Sequence,Composition,OffthreadVideo,staticFile,useCurrentFrame,registerRoot,interpolate} from 'remotion';
import '@fontsource-variable/space-grotesk';

function Portrait({file,words,title,frames,shots=[],cuts=[0],zoom=false}) {
  const f=useCurrentFrame(), t=f/30;
  const cut=cuts.filter(x=>x<=f).length-1;
  const scale=zoom?1+.018*(cut%2)+.025*(1-Math.exp(-(f-cuts[cut])/55)):1;
  const i=words.findIndex(w=>t>=w.start && t<w.end);
  const line=i<0?[]:words.filter(w=>w.group===words[i].group);
  const enter=interpolate(f,[0,15,74,90],[0,1,1,0],{extrapolateRight:'clamp'});
  return <AbsoluteFill style={{background:'#101820',color:'white',fontFamily:'Space Grotesk Variable,sans-serif'}}>
    <OffthreadVideo src={staticFile(file)} muted style={{width:'100%',height:'100%',transform:'scale('+scale+')'}}/>
    {shots.map(shot=>{
      const age=f-shot.at;
      const opacity=Math.max(0,Math.min(1,age/6,(shot.length-age)/6));
      const style={width:'100%',height:'100%',objectFit:'contain',transform:'scale('+(1+age*.0007)+')'};
      return <Sequence key={shot.at} from={shot.at} durationInFrames={shot.length}>
        <AbsoluteFill style={{background:'#0b1822',opacity}}>
          {/\.(mov|mp4)$/i.test(shot.file)?<OffthreadVideo muted src={staticFile(shot.file)} style={style}/>:<Img src={staticFile(shot.file)} style={style}/>}
        </AbsoluteFill>
      </Sequence>
    })}
    <AbsoluteFill style={{background:'linear-gradient(transparent 68%,rgba(3,12,19,.44))'}}/>
    {title&&<div style={{position:'absolute',left:78,bottom:550,borderLeft:'8px solid #82e6cf',padding:'12px 32px',background:'#091925e8',fontSize:46,maxWidth:880,opacity:enter,transform:'translateX('+((enter-1)*48)+'px)'}}>{title}</div>}
    {line.length>0&&<div style={{position:'absolute',bottom:314,alignSelf:'center',maxWidth:900,background:'#09131ee6',padding:'18px 32px',borderRadius:20,textAlign:'center',fontWeight:700,fontSize:62,overflowWrap:'anywhere'}}>
      {line.map(w=><span key={w.start} style={{color:w===words[i]?'#84f1d2':'white'}}>{w.text} </span>)}
    </div>}
    <div style={{position:'absolute',bottom:245,left:90,width:900,height:5,background:'#ffffff42'}}>
      <div style={{background:'#84f1d2',width:(100*(f+1)/frames)+'%',height:5}}/>
    </div>
  </AbsoluteFill>
}
registerRoot(()=> <Composition id="TalkingHead" component={Portrait} width={1080} height={1920} fps={30} durationInFrames={30} defaultProps={{frames:30,words:[]}} calculateMetadata={({props})=>({durationInFrames:props.frames})}/>);

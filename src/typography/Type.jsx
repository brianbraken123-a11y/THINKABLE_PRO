import React from 'react';
import {pop} from '../motion';
export const Type=({f,children,size=200,y,color})=><div style={{position:'absolute',top:y,width:'100%',textAlign:'center',whiteSpace:'nowrap',fontSize:size,fontWeight:700,letterSpacing:'-.079em',lineHeight:1,color,overflow:'hidden',paddingBottom:16}}>{[...children].map((l,i)=><span key={i} style={{display:'inline-block',translate:'0 '+(110-110*pop(f-i*1.25))+'%'}}>{l===' '?'\u00a0':l}</span>)}</div>;

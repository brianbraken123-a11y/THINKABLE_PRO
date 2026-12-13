import React,{useLayoutEffect,useRef} from 'react';
// Project a torus knot as depth-sorted, machined glass discs.
export function Orbit({f,size=1080,y=920,scale=1,light=false}){
 const ref=useRef(null);
 useLayoutEffect(()=>{
 const c=ref.current.getContext('2d'),a=f*.021,b=.7*Math.sin(f*.032);
 const C=Math.cos,S=Math.sin;
 c.reset();c.translate(600,600);
 const points=Array.from({length:154},(_,i)=>{
 const t=i*Math.PI/77+a*.28,r=284+120*C(3*t);
 const x=r*C(2*t),v=r*S(2*t),z=177*S(3*t);
 const h=v*C(b)-z*S(b),d=z*C(b)+v*S(b);
 return [x*C(a)-h*S(a),h*C(a)+x*S(a),d,t];
 });
 for(const [x,y,z,t] of points.sort((p,q)=>p[2]-q[2])){
 c.save(); c.translate(x,y);c.rotate(t*2+a);c.scale(.53+.28*(1+C(3*t)),1);
 const R=117+z*.095;
 const g=c.createLinearGradient(-R,-R,R,R);
 const lime=S(t*3+f*.043)>.73;
 const colors=lime?['#495909','#f5ffbd','#c2ff24','#769200','#192318']:['#221663','#eeefff','#9a91ff','#4931ea','#130a40'];
 colors.forEach((col,i)=>g.addColorStop([0,.24,.38,.64,1][i],col));
 c.beginPath();c.arc(0,0,R,0,7);c.fillStyle=g;c.fill();
 c.strokeStyle=light?'#15113c':'#080726';c.lineWidth=3;c.stroke();
 c.strokeStyle='#ffffff9c';c.lineWidth=2;c.beginPath();c.arc(0,0,R-3,3,5.9);c.stroke();c.restore();
 }
 },[f,light]);
 return <canvas ref={ref} width={1200} height={1200} style={{position:'absolute',width:size,left:'50%',top:y,transform:'translate(-50%,-50%) scale('+scale+')'}}/>;
}

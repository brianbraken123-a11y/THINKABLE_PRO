import {spring} from 'remotion';
export const pop=(frame)=>spring({frame:Math.max(0,frame),fps:30,config:{damping:17,stiffness:128}});
export const ramp=(f,n)=>Math.min(1,Math.max(0,f/n));
export const ease=(f,n)=>1-(1-ramp(f,n))**4;

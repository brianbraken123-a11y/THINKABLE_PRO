import React from 'react';
import {ease} from '../motion';
export const Iris=({f,color})=>f>=-8&&f<14?<div style={{position:'absolute',inset:0,background:color,clipPath:'circle('+(f<0?110*ease(f+8,8):110*(1-ease(f,14)))+'% at 78% 65%)'}}/>:null;

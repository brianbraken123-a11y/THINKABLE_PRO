import {Troli} from "./compositions/Troli";
import {Affiliate} from "./compositions/Affiliate";
import {Spot} from './effects/Spot';
import React from 'react';
import {Composition,registerRoot} from 'remotion';
import '@fontsource-variable/space-grotesk';
import {Demo} from './compositions/Demo';
const specs={width:1080,height:1920,fps:30,durationInFrames:450};
registerRoot(()=> <><Composition id="Troli" component={Troli} {...specs} durationInFrames={720} defaultProps={{seconds:24}} calculateMetadata={({props})=>({durationInFrames:30*props.seconds})}/><Composition id="Affiliate" component={Affiliate} {...specs} durationInFrames={750} defaultProps={{seconds:25}} calculateMetadata={({props})=>({durationInFrames:30*Math.min(35,Math.max(20,Math.round(props.seconds)))})}/><Composition id="ProductionDemo" component={Demo} {...specs}/><Composition id="Spot" component={Spot} {...specs}/></>);

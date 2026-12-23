import {svg} from './dom.mjs'
export function illustrate(p){
 const line=(x1,y1,x2,y2)=>svg(p,'line',{x1,y1,x2,y2,stroke:'white',opacity:.6})
 const dot=(cx,cy,r)=>svg(p,'circle',{cx,cy,r,fill:'var(--accent)'})

 for(let i=0;i<6;i++){line(i*45,0,290-i*16,145);line(0,27*i,300,120-i*16)}
 for(let [x,y] of [[110,55],[186,88],[240,65]]){dot(x,y,7);svg(p,'circle',{cx:x,cy:y,r:36,stroke:'white',fill:'none'})}
}

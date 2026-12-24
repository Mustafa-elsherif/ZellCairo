import {svg,get} from './dom.mjs'
export function map(points,sites,rows){
 const area=get('network')
 area.replaceChildren()
 const x=points.map(v=>v[0]),y=points.map(v=>v[1])
 const l=Math.min(...x),top=Math.max(...y)
 const scale=Math.min(630/((Math.max(...x)-l)*.866),320/(top-Math.min(...y)))
 const root=svg(area,'svg',{viewBox:'0 0 660 350',role:'img','aria-label':document.documentElement.lang==='en'?'Transit stops with proposed shelters in purple':'توزيع المحطات ونقاط الاختيار بالبنفسجي'})
 const at=i=>({cx:330+(x[i]-(l+Math.max(...x))/2)*scale*.866,cy:15+(top-y[i])*scale})
 points.forEach((_,i)=>svg(root,'circle',{...at(i),r:1.45,fill:'#a7b2c6'}))
 sites.forEach((s,i)=>svg(svg(root,'circle',{...at(s),r:4,fill:'#623bc2',stroke:'white'}),'title',{},rows[i][0]))
}

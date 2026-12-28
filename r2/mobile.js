function pencil12(){
 const group=L.layerGroup().addTo(M),box=document.createElement('div')
 box.id='sketch12';$('mw').append(box)
 let kind='',points=[],redo=[],expanded=false
 const path={line:'M3 19L10 6l5 8 6-10',area:'M3 5l15-2 3 15-12 3z',undo:'M9 4L3 10l6 6M3 10h11q7 0 7 9',redo:'M15 4l6 6-6 6M21 10H10q-7 0-7 9',kit:'M4 17L17 4l3 3L7 20H4zM14 7l3 3'}
 const btn=(k,label,disabled=false)=>'<button type="button" data-pen="'+k+'" '+(disabled?'disabled':'')+' aria-pressed="'+(k===kind)+'">'+(path[k]?'<svg viewBox="0 0 24 24"><path d="'+path[k]+'"/></svg>':'')+label+'</button>'
 function render(){
 group.clearLayers()
 let length=0
 for(let i=1;i<points.length;i++)length+=M.distance(points[i-1],points[i])
 if(points.length){
 const poly=kind==='area'&&points.length>=3
 if(poly)length+=M.distance(points[0],points.at(-1))
 ;(poly?L.polygon:L.polyline)(points,{color:'#ffbe41',weight:4,interactive:false}).addTo(group)
 points.forEach((v,i)=>L.marker(v,{draggable:true,icon:L.divIcon({className:'knob12',iconSize:[18,18]})}).on('dragend',e=>{points[i]=e.target.getLatLng();redo=[];render()}).addTo(group))
 }
 box.innerHTML=btn('kit',expanded?'Zwiń':'Rysuj')+(expanded?btn('line','Trasa')+btn('area','Obszar')+btn('undo','Cofnij',!points.length)+btn('redo','Ponów',!redo.length)+btn('clear','Usuń szkic'):'')+(kind?'<small>Szkic lokalny • '+Math.round(length)+' m</small>':'')
 }
 box.onclick=e=>{
 const k=e.target.closest('button')?.dataset.pen
 if(!k)return
 if(k==='kit')expanded=!expanded
 if(k==='line'||k==='area'){kind=k;celOff()}
 if(k==='undo'&&points.length)redo.push(points.pop())
 if(k==='redo'&&redo.length)points.push(redo.pop())
 if(k==='clear'&&(!points.length||confirm('Usunąć lokalny szkic?'))){points=[];redo=[];kind=''}
 render()
 }
 M.on('click',e=>{if(expanded&&kind&&$('cel').hidden){points.push(e.latlng);redo=[];render()}})
 render()
}

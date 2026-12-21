"""Horizontal chronological edition. Unknown birth dates stay outside the year scale."""
import html,re,json
def render(people,original):
 e=html.escape
 items=[]
 for m in re.finditer(r'<div class="time-event" data-year="(\d+)" data-branch="([^"]+)" data-status="([^"]+)">.*?<h3><a href="#([^"]+)">(.*?)</a></h3><p>(.*?)</p>',original,re.S):
  year,branch,status,target,title,detail=m.groups()
  items.append(dict(year=int(year),branch=html.unescape(branch),status=status,target=target,title=html.unescape(title),detail=html.unescape(detail)))
 data={'people':people,'events':items}
 controls=original[original.index('<div class="time-controls">'):original.index('<div class="time-list">')]
 return '''<section id="timeline"><h2>Five centuries of family history</h2><p>1500 → 2030 · Read from left to right. Each person has a row. Bars join known birth and death dates, circles show births, and diamonds show deaths. Use Show to view people or events separately. Dashed links mark proposed relationships. People without a dated birth appear in a separate column beyond the year scale.</p>'''+controls+'''<div class="atlas-tools"><label>Show <select id="atlas-view"><option value="both">People and events</option><option value="people">People only</option><option value="events">Events only</option></select></label><label><input id="atlas-links" type="checkbox"> Show family connections</label><label>Zoom <input id="atlas-zoom" type="range" min="1" max="12" value="6"></label><button type="button" id="atlas-fit">Fit all years</button><button type="button" id="atlas-now">Go to 1800</button><span>Drag the bottom scrollbar or scroll sideways. Select a name or event to read its source.</span></div><div class="atlas-scroll" tabindex="0" aria-label="Family history chart from 1500 to 2030"><div id="atlas"></div></div><p>Solid links follow the indexed pedigree and do not certify every relationship. Unverified proposed Ohio and Kunkletown families remain in research events. People with unknown death dates have a birth marker only. Hover or select an entry to read more. Ship passengers remain separate research records.</p></section><script type="application/json" id="atlas-data">'''+json.dumps(data,ensure_ascii=False).replace('</','<\\/')+'''</script>'''
CSS="""
.atlas-tools{display:flex;align-items:center;flex-wrap:wrap;gap:15px;margin:15px 0;font:13px system-ui}.atlas-tools input[type=range]{width:160px;padding:0}.atlas-tools input[type=checkbox]{width:auto}.atlas-tools select{padding:8px;border:1px solid #b5b6a0;border-radius:5px;background:#fff}.atlas-scroll{width:100%;max-height:80vh;overflow:auto;border:1px solid #b5b6a0;background:#fffcf5;border-radius:7px}#atlas{position:relative;font:13px system-ui}#atlas svg{display:block;max-width:none}#atlas .atlas-label{font-size:13px;fill:#174b40}#atlas .year-label{font-size:14px;fill:#604b29}#atlas a:hover text{fill:#b64d27}#timeline{max-width:none}main:has(#timeline){max-width:1600px}
"""
JS=r"""
const ad=JSON.parse(document.getElementById('atlas-data').textContent);
const ac=['time-branch','time-status','time-from','time-to','time-query'].map(id=>document.getElementById(id));
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function drawAtlas(){
 const scale=+document.getElementById('atlas-zoom').value, start=1500,end=2030,left=260,edge=left+530*scale, width=edge+440;
 const [branch,status,lo,hi,query]=ac.map(x=>x.value),q=query.trim().toLowerCase();
 const branchOf=id=>+id.slice(1)>=29?'Maternal':+id.slice(1)<=14||['P21','P22','P23','P28'].includes(id)?'Musselman':'Frable & Thomann';
 const match=(b,s,y,t)=> (!branch||branch===b)&&(!status||status===s)&&(!y||(!lo||y>=+lo)&&(!hi||y<=+hi))&&t.toLowerCase().includes(q);
 const mode=document.getElementById('atlas-view').value;
 const showLinks=document.getElementById('atlas-links').checked;
 const positions={},rows=[];let y=80;
 for(const [id,[name,parents,note,sources]] of Object.entries(ad.people)){
  const m=note.match(/^(?:c\. )?(\d{4})(?:–(\d{4}))?/);
  const known={P05:[1633,null],P36:[1858,1916],P44:[1819,1908],P45:[1833,1912]};
  const birth=m?+m[1]:(known[id]?.[0]||null),death=m&&m[2]?+m[2]:(known[id]?.[1]||null);
  const st=+id.slice(1)<8?'Proposed':'Recorded',b=branchOf(id);
  if(mode==='events'||!match(b,st,birth,name+' '+note))continue;
  positions[id]={x:birth?left+(birth-start)*scale:edge+35,y};
  rows.push({id,name,parents,note,birth,death,st,b,y});y+=49;
 }
 const events=mode==='people'?[]:ad.events.filter(v=>match(v.branch,v.status,v.year,v.title+' '+v.detail)&&!/[·] (birth|death)$/.test(v.title));
 const eventsY=y+65;
 let evY=eventsY+45;
 const evs=events.map(v=>{let row={...v,y:evY};evY+=105;return row});
 const height=evY+45;
 let svg='<svg xmlns="http://www.w3.org/2000/svg" width="'+width+'" height="'+height+'" role="img" aria-label="Horizontal family history and chronology"><defs><marker id="arrow" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto"><path d="M0 0L6 3L0 6" fill="none" stroke="#9c805b"/></marker></defs><rect width="'+width+'" height="'+height+'" fill="#fffcf5"/>';
 for(let yr=start;yr<=end;yr+=10){let x=left+(yr-start)*scale;svg+='<path d="M'+x+' 38V'+height+'" stroke="'+(yr%50?'#eee8d9':'#cdc0a6')+'"/>';if((yr%50===0&&!(scale<2&&yr===2000))||yr===2030)svg+='<text class="year-label" x="'+x+'" y="27">'+yr+'</text>'}
 svg+='<path d="M'+edge+' 38V'+height+'" stroke="#977a4d" stroke-dasharray="5 4"/><text x="'+(edge+55)+'" y="27">Birth date unrecorded · outside time scale</text>';
 for(const r of rows){
  const p=positions[r.id];
  for(const pid of (showLinks?(r.parents.match(/P\d+/g)||[]):[])){
   const par=positions[pid];if(!par||!r.birth||par.x>edge)continue;
   const proposed=r.st==='Proposed'||+pid.slice(1)<8;
   svg+='<path d="M'+par.x+' '+par.y+' C'+(par.x+30)+' '+par.y+','+(p.x-30)+' '+p.y+','+p.x+' '+p.y+'" fill="none" stroke="#ad987a" opacity=".65" '+(proposed?'stroke-dasharray="5 4"':'')+' marker-end="url(#arrow)"/>';
  }
 }
 for(const r of rows){
  const p=positions[r.id],color=r.b==='Maternal'?'#2b716b':r.b==='Musselman'?'#8a642e':'#536e95';
  svg+='<rect x="0" y="'+(r.y-21)+'" width="250" height="45" fill="#f3eedf"/><a href="#'+r.id+'"><title>'+esc(r.note)+'</title><text class="atlas-label" x="10" y="'+(r.y-4)+'">'+esc(r.name.length>32?r.name.slice(0,30)+'…':r.name)+'</text><text x="10" y="'+(r.y+13)+'" fill="#876b49" font-size="11">'+r.id+' · '+esc(r.b)+'</text>';
  if(r.birth){
   let x2=left+((r.death||r.birth)-start)*scale;
   svg+='<path d="M'+p.x+' '+r.y+'H'+x2+'" stroke="'+color+'" stroke-width="8" opacity=".4" '+(r.st==='Proposed'?'stroke-dasharray="6 4"':'')+'/>';
   if(r.death)svg+='<path d="M'+x2+' '+(r.y-6)+'l6 6 -6 6 -6 -6Z" fill="'+color+'"/>';
   svg+='<circle cx="'+p.x+'" cy="'+r.y+'" r="6" fill="'+color+'"/><text x="'+(p.x+10)+'" y="'+(r.y-10)+'" fill="'+color+'">'+r.birth+(r.death?'–'+r.death:' · birth')+(r.st==='Proposed'?' · proposed':'')+'</text>';
  }else svg+='<text x="'+p.x+'" y="'+r.y+'" fill="'+color+'">'+esc(r.name)+' · date unknown · parents '+esc(r.parents)+'</text>';
  svg+='</a>';
 }
 svg+='<text x="12" y="'+eventsY+'" font-size="24" fill="#174b40">Events &amp; research hypotheses</text>';
 const wrap=(text,max)=>{const lines=[];let line='';for(const word of text.split(/\s+/)){if((line+' '+word).trim().length>max&&line){lines.push(line);line=word}else line=(line+' '+word).trim()}if(line)lines.push(line);return lines};
 for(const r of evs){
  let x=left+(r.year-start)*scale;
  svg+='<rect x="0" y="'+(r.y-24)+'" width="'+width+'" height="101" fill="'+(evs.indexOf(r)%2?'#f1eee4':'#fffcf5')+'"/><text x="12" y="'+r.y+'" fill="#876b49">'+esc(r.branch)+' · '+r.year+'</text><a href="#'+r.target+'"><title>'+esc(r.detail)+'</title><circle cx="'+x+'" cy="'+r.y+'" r="6" fill="'+(r.status==='Recorded'?'#287064':'#ac6a30')+'"/>';
  wrap(r.title,54).slice(0,2).forEach((line,i)=>svg+='<text x="'+(x+14)+'" y="'+(r.y+i*19)+'" fill="#174b40" font-weight="600">'+esc(line)+'</text>');
  wrap(r.status+' · '+r.detail,72).slice(0,2).forEach((line,i)=>svg+='<text x="'+(x+14)+'" y="'+(r.y+43+i*17)+'" fill="#69583e" font-size="12">'+esc(line)+'</text>');
  svg+='</a>';
 }
 svg+='</svg>';document.getElementById('atlas').innerHTML=svg;
 document.getElementById('time-count').textContent=rows.length+' people · '+events.length+' events';document.getElementById('time-empty').hidden=rows.length+events.length!==0;
}
ac.forEach(c=>c.addEventListener('input',drawAtlas));
document.getElementById('atlas-view').onchange=drawAtlas;
document.getElementById('atlas-links').onchange=drawAtlas;
document.getElementById('atlas-zoom').oninput=drawAtlas;
document.getElementById('atlas-fit').onclick=()=>{document.getElementById('atlas-zoom').value=1;drawAtlas();document.querySelector('.atlas-scroll').scrollLeft=0};
document.getElementById('atlas-now').onclick=()=>document.querySelector('.atlas-scroll').scrollLeft=260+300*(+document.getElementById('atlas-zoom').value);
document.getElementById('time-reset').onclick=()=>{ac.forEach((c,i)=>c.value=i===2?'1500':i===3?'2030':'');drawAtlas()};
drawAtlas();
"""

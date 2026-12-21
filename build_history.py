"""Run with Python 3 and markdown2 2.5.3 to rebuild the standalone edition."""
from pathlib import Path
import base64,csv,html,re,os
import timeline
import horizontal_timeline
import markdown2
os.chdir(Path(__file__).parent/'outputs')
e=html.escape
def read(name):
    return list(csv.reader(Path('Source/'+name+'.csv').open()))[1:]
people={row[0]:row[1:] for row in read('People')}
refs=read('Citations')
chapters={'Family-History/History':'Generations & migration','Family-History/Kunkletown':'Kunkletown Frables','Family-History/Sachse':'Sachse sisters','Family-History/Peter':'Peter Mosiman','Family-History/Laurel':'The Laurel voyage','Family-History/Woods':'Woods & Corbett','Family-History/Chester':'Woods & Ball','Family-History/Ball':'Daniel & Alvira Ball','Church-History/History':'Church history','Church-History/Teachings':'Teachings & recordings'}
chapters['Family-History/Mosiman-Connections']='Mosiman & Musselman connections'
chapters['Family-History/BFC-Research']='BFC family collection & sources'
chapters['Family-History/Jonas-Newspapers']='Jonas newspaper collection'
chapters['Family-History/Jacob-Passenger-Index']='Jacob passenger index & ships'
chapters['Family-History/Ships-Before-1724']='Ships before 1724'
chapters['Family-History/Mennonite-Encyclopedia-1957']='Encyclopedia and 1743 account'
chapters['Family-History/Jacob-Anna-Landis']='Jacob, Anna and Landis records'
chapters['Family-History/Pioneers-Family-Page-Guide']='Passenger index page guide'
chapters['Family-History/Samuel-1732-John-Anna']='Hans and Anna on Samuel, 1732'
chapters['Family-History/Bern-Mosimann-Archive']='Bern Mosimann archive in English'
chapters['Family-History/Musselman-Arrival-Timeline']='Musselman arrivals and chronology'
ids={p+'.md':'chapter'+str(i) for i,p in enumerate(chapters)}
ids.update({'README.md':'home','Source/Sources.md':'sources','Source/Lineage.md':'people','Diagrams/Family.md':'charts'})
images=list(sorted(Path('Diagrams').glob('*.svg')))+list(sorted(p for p in Path('Source/Originals').iterdir() if p.suffix in ('.png','.jpg')))
ids.update({str(p):'img'+p.stem for p in images})
def link(id,label):
    return f'<a href="#{id}">{e(label)}</a>'
def person(p):
    return link(p,people[p][0])
def branch(p):
    name,par,notes,src=people[p]
    parents=re.findall(r'P\d+',par)
    if p=='P40': parents.reverse()
    if p=='P18': parents.append('P26')
    if p=='P37': parents.append('P45')
    status='proposed' if int(p[1:])<=6 else 'parentage disputed' if p=='P07' else 'probable mother' if p in ['P26','P45'] else ''
    label=person(p)+(' <small>'+status+'</small>' if status else '')
    children=''.join(branch(x) for x in parents)
    return '<li>'+label+('<ul>'+children+'</ul>' if children else '')+'</li>'
def chapter(path):
    md=Path(path).read_text()
    md=re.sub(r'^\[Project index\].*$','',md,flags=re.M)
    chart='[Open family diagram](../Diagrams/'+Path(path).stem+'.svg)'
    if 'Kunkletown' in path:
        chart='> Moses Frable → George Frable and Miss Buck → Joseph, John, David, Conrad and George. Joseph and Mary Moyer were parents of Reuben Frable.'
    md=re.sub(r'```mermaid.*?```',chart,md,flags=re.S)
    def resolve(m):
        url=m[1]
        if url.startswith(('https:','http:','#')): return m[0]
        file,_,anchor=url.partition('#')
        key=os.path.normpath(os.path.join(os.path.dirname(path),file))
        return ('href="'+key+'"') if key not in ids else 'href="#'+(anchor or ids[key])+'"'
    body=markdown2.markdown(md,extras=['tables','strike'])
    body=body.replace('../Source/Originals/Ball-1900-rows.png','data:image/png;base64,'+base64.b64encode(Path('Source/Originals/Ball-1900-rows.png').read_bytes()).decode())
    return re.sub(r'href="([^"]+)"',resolve,body)
out=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Frable • Family &amp; Church History</title>
<style>
'''+timeline.CSS+horizontal_timeline.CSS+'''
*{box-sizing:border-box}body{margin:0;background:#f8f4ea;color:#253c35;font:17px/1.62 Georgia,serif}header{background:#123f37;color:#fff9e8;padding:38px 6vw 32px}header h1{font-size:clamp(40px,7vw,78px);font-weight:400;letter-spacing:-.04em;line-height:1.03;margin:14px 0}header p{margin:0;color:#e7d8b9}small,nav,input,button,summary,.tag{font:600 13px/1.5 system-ui,sans-serif}small,.tag{color:#924628}.tag{letter-spacing:.16em;text-transform:uppercase}header .tag{color:#e9c288}nav{display:flex;gap:20px;align-items:center;overflow:auto;white-space:nowrap;background:#fffcf5;border-bottom:1px solid #d6cfbc;padding:14px 5vw;position:sticky;top:0;z-index:3}nav a{text-decoration:none}a{color:#116053;text-underline-offset:3px}a:hover{color:#a94a20}main{max-width:1160px;margin:auto;padding:24px 4vw 100px}section,article,figure{margin:0 0 32px}h1,h2,h3{line-height:1.2;font-weight:normal}h2,article h1{font-size:34px}h3{font-size:24px}article{max-width:780px;margin:auto;overflow-wrap:anywhere}article h2{font-size:27px;margin-top:40px}input{width:100%;border:1px solid #aaa693;padding:14px 18px;border-radius:6px;background:#fffdf7;font-size:16px}button,summary{cursor:pointer;color:#164b41}button{background:#fffdf7;border:1px solid #aaa693;padding:8px 13px;border-radius:6px}.grid,.tree>li>ul{display:grid;grid-template-columns:1fr 1fr;gap:16px}.card,.tree>li>ul>li,figure,details{background:#fffdf7;border:1px solid #dbd5c5;border-radius:8px;padding:16px;margin:8px 0}.tree,.tree ul{list-style:none;padding:0}.tree>li{text-align:center}.tree>li>a{display:inline-block;background:#17483f;color:white;padding:8px 24px;border-radius:24px}.tree>li>ul>li{text-align:left;border-top:4px solid #a85530}.tree>li>ul>li+li{border-top-color:#287064}.tree>li>ul>li>a{font-size:22px}.tree ul ul{padding-left:clamp(7px,1vw,14px);border-left:1px solid #bcad91}.tree ul ul li:before{content:'─ ';color:#bcad91}.tree li{padding-top:6px}.tree a{text-decoration:none}.tree a:hover{text-decoration:underline}.card h3{margin:4px 0}.card p{margin:5px 0}blockquote{margin:15px 0;border-left:3px solid #a85530;padding:10px 20px;background:#efe7d7}table{display:block;overflow:auto;border-collapse:collapse;font-size:15px}th,td{padding:8px;text-align:left;border-bottom:1px solid #ddd2bd}figure{overflow:auto}figure img{cursor:zoom-in}img{display:block;max-width:100%;margin:auto}img.large{cursor:zoom-out;max-width:none;min-width:1200px}figcaption{margin-bottom:12px}summary{font-size:16px}.row{padding:12px 0;border-bottom:1px solid #d6cfbc;overflow-wrap:anywhere}small{display:inline-block} [id]{scroll-margin-top:75px}:target.card,:target.row{background:#fbe6bb} [hidden]{display:none!important}footer{margin-top:50px;border-top:1px solid #bcad91;padding-top:16px}
@media(max-width:780px){.grid,.tree>li>ul{grid-template-columns:1fr}.tree>li>ul>li{padding:10px}.tree{font-size:15px}nav{gap:15px}}
@media print{nav,input,button,footer,#matches{display:none}header{background:white;color:black}header p{color:black}.card,figure{break-inside:avoid}img.large{min-width:0;max-width:100%}}
</style>
<header><div class="tag">Private family archive</div><h1>The Frable Family</h1><p>Family &amp; church history · From Pennsylvania to Oklahoma and beyond</p></header>
<nav><a href="#timeline">Timeline</a><a href="#home">Family tree</a><a href="#stories">Chapters</a><a href="#people">People</a><a href="#charts">Diagrams</a><a href="#sources">Sources</a><a href="#search">Search</a></nav>
<main><input type="search" id="search" aria-label="Search the archive" placeholder="Search names, places, chapters or source numbers…"><div id="matches" aria-live="polite"></div>
<section id="home"><h2>Two sides of the family</h2><p>Start with the narrator and follow the indented lines back to parents. Select any name for family connections and evidence. The people index also includes siblings and other relatives.</p>''']
out.append('<ul class="tree">'+branch('P40')+'</ul>')
out.append('</section>'+horizontal_timeline.render(people,timeline.render(people))+'<section>')
out.append('''<h2>Where the records leave gaps</h2><div class="grid"><div class="card"><div class="tag">Frable</div><h3><a href="#chapter1">Who were Louis’s parents?</a></h3>The family remembers Kunkletown. A county history traces local Frables to Moses, but the generations connecting Louis to that household remain unknown. England and Switzerland are competing origin claims.</div><div class="card"><div class="tag">Mosiman and Musselman</div><h3><a href="#chapter4">Who crossed the Atlantic?</a></h3>The proposed Swiss line reaches Peter Mosiman around 1520. The relationship between Michael Mosiman and Jacob Musselman and the ship of arrival remain open.</div><div class="card"><div class="tag">Woods and Ball</div><h3><a href="#imgBall-1900-rows">Read the 1900 census</a></h3>Rosetta appears as Daniel’s daughter in Oklahoma Territory. Daniel and both his parents were recorded as English-born. His parents’ names are still unknown.</div><div class="card"><div class="tag">Woods</div><h3><a href="#chapter6">Where was Thomas’s family from?</a></h3>Two censuses point to Illinois for Thomas and both parents. See the 1910 household with his sons and nephew Ira Ball.</div><div class="card"><div class="tag">Church history</div><h3><a href="#chapter8">The Upper Milford meeting</a></h3>In 1858 David Musselman hosted a gathering in his home. Follow the family through the congregations, publications and ministries that grew over the next generations.</div></div></section>
<section id="stories"><h2>Chapters</h2><div class="grid">''')
for i,(path,title) in enumerate(chapters.items()):
    out.append(f'<div class="card"><small>{i+1:02} · {"Family" if path.startswith("Family-History/") else "Church"}</small><h3>{link("chapter"+str(i),title)}</h3></div>')
out.append('</div></section>')
for path,id in list(ids.items())[:len(chapters)]:
    out.append(f'<article id="{id}">'+chapter(path)+'<p><a href="#stories">↑ All chapters</a></p></article>')
out.append('<section id="people"><h2>People index</h2>')
for p,(name,par,note,src) in people.items():
    rel=[person(x) for x in re.findall('P[0-9]+',par)]
    kids=[person(k) for k,v in people.items() if p in v[1]]
    out.append(f'<div class="card" id="{p}"><small>{p}</small><h3>{e(name)}</h3><p>{e(note)}</p>')
    for label,values in [('Indexed parents',rel),('Indexed children',kids),('Evidence',[link(s,s) for s in src.split()])]:
        if values: out.append('<p>'+label+' · '+' · '.join(values)+'</p>')
    if p=='P24':out.append(link('chapter1','Kunkletown research'))
    out.append('</div>')
out.append('</section><section id="charts"><h2>Branch diagrams &amp; original records</h2><p>These diagrams preserve earlier research stages. See the census and individual chapters for later findings. Select an image to enlarge it.</p>')
for p in images:
    typ={'.svg':'svg+xml','.png':'png','.jpg':'jpeg'}[p.suffix]
    out.append(f'<figure id="{ids[str(p)]}"><figcaption>{p.stem.replace("-"," ")} · <button type="button">Enlarge</button></figcaption><img loading="lazy" alt="{p.stem}" src="data:image/{typ};base64,{base64.b64encode(p.read_bytes()).decode()}"></figure>')
out.append('</section><section id="sources"><h2>Sources &amp; research leads</h2><p>External records require internet access. A citation may identify a lead or competing account. See each chapter for the assessment.</p>')
for s,title,url,used,persons in refs:
    assert not url or url.startswith(('https://','http://'))
    out.append(f'<div class="row" id="{s}"><small>{s}</small> &nbsp; '+(link('',title).replace('href="#"',f'href="{e(url)}"') if url else e(title))+'</div>')
out.append('''</section><footer>Private family edition · Contains information about living relatives. <a href="#home">Back to the tree</a></footer></main>
<script>
'''+horizontal_timeline.JS+'''
const q=document.querySelector('input'), matches=document.querySelector('#matches');
const index=[...document.querySelectorAll('article,#people .card,.row,figure')].map(el=>[el.id,el.querySelector('h1,h3,figcaption')?.textContent||el.textContent,el.textContent.toLowerCase()]);
q.oninput=()=>{
 const term=q.value.trim().toLowerCase();matches.replaceChildren();if(!term)return;
 const found=index.filter(([id,name,text])=>text.includes(term));
 matches.append(found.length+' results');
 for(const [id,name,text] of found){
 const a=document.createElement('a');a.href='#'+id;a.textContent=name;
 const d=document.createElement('div');d.className='row';d.append(a);
 if(id.startsWith('chapter')){const i=text.indexOf(term);d.append(' …'+text.slice(Math.max(0,i-32),i+term.length+48)+'…')}
 matches.append(d)}
};
matches.onclick=ev=>{if(ev.target.closest('a')){q.value='';matches.replaceChildren()}};
document.querySelectorAll('figure').forEach(f=>f.onclick=()=>{f.querySelector('button').textContent=f.querySelector('img').classList.toggle('large')?'Fit to page':'Enlarge'});
document.querySelectorAll('a[href^="http"]').forEach(a=>{a.target='_blank';a.rel='noopener noreferrer'});
</script></html>''')
Path('Frable-Family-History.html').write_text('\n'.join(out))

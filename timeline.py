"""Offline timeline generated from indexed notes and curated research events."""
import html,re,json
def render(people):
 events=[]
 def add(y,b,title,detail,status,target):
  events.append(dict(year=y,branch=b,title=title,detail=detail,status=status,target=target))
 for p,(name,par,note,src) in people.items():
  branch='Maternal' if int(p[1:])>=29 else 'Musselman' if int(p[1:])<=14 or p in ['P21','P22','P23','P28'] else 'Frable & Thomann'
  m=re.match(r'(?:c\. )?(\d{4})(?:–(\d{4}))?',note)
  if m:
   status='Proposed' if int(p[1:])<8 else 'Recorded'
   add(int(m[1]),branch,name+' · birth',note,status,p)
   if m[2]:add(int(m[2]),branch,name+' · death',note,status,p)
 rows=[
 (1633,'Musselman','Christen Mosimann at Aulennest','Possible Swiss ancestor. The link to the American immigrant remains open.','Proposed','P05'),
 (1720,'Migration','Swiss-to-Pennsylvania crossing under investigation','Approximate search period only. No 1720 ship has been established.','Proposed','chapter4'),
 (1730,'Musselman','Jacob and Johannes on reported road petition','Secondary source lists both in Bucks County. Original petition not inspected.','Reported','S212'),
 (1732,'Migration','Samuel: John and Anna Mosiman','August 11 qualification. Ages 23 and 20. No ancestral relationship proved.','Recorded','chapter20'),
 (1734,'Musselman','Jacob named in reported naturalization petition','HSP locator found. Identity and original signature need verification.','Reported','S202'),
 (1737,'Migration','Charming Nancy: Anna Mussellmann','October 8 qualification. Named passenger, age and identity unresolved.','Recorded','chapter20'),
 (1743,'Musselman','Allen land purchases reported','Adjoining Landis and Musselman deeds. This is not a landing date.','Reported','chapter16'),
 (1753,'Migration','Patience: Hans Musselmann, age 22','September 17 qualification. Distinct from the adult John on Samuel 1732 if ages correct.','Recorded','chapter20'),
 (1769,'Migration','Minerva: Jacob Musselman','October 13 qualification. Not identified as early Bucks Jacob.','Recorded','S191'),
 (1785,'Migration','Lydia: Michael and Barbara household','October 29 sworn list. Child Jacob belongs to a later migration.','Recorded','S192'),
 (1794,'Frable & Thomann','George Frable land entry','January 20 · 200 acres in Chestnuthill Township.','Recorded','S127'),
 (1797,'Frable & Thomann','Moses Frable land entry','April 3 · 165 acres in Chestnuthill Township. Relationship to Louis remains open.','Recorded','S127'),
 (1857,'Woods research','Henry Woods and Sarah E. McKinley','September 17 · Fulton County marriage index. Proposed parents of Thomas.','Proposed','S140'),
 (1858,'Church','David Musselman hosts the Upper Milford gathering','A family home becomes a meeting place in the church history.','Recorded','P10'),
 (1859,'Musselman','Jonas Musselman marries Lucy Ann Brunner','Reported marriage joins the Brunner and Musselman lines.','Recorded','P11'),
 (1860,'Woods research','Thomas H. Woods in Liverpool','Age two with Henry and Sarah. Ohio birthplaces for the adults conflict with the later Oklahoma reports.','Proposed','S138'),
 (1864,'Woods research','Henry Woods and Mary Hill','December 1 · Fulton County marriage index. Identification with the Liverpool father remains provisional.','Proposed','S140'),
 (1870,'Woods research','Thomas H. Woods, age eleven','Liverpool Township household with Henry and Mary. Connection to Oklahoma unverified.','Proposed','S139'),
 (1880,'Woods research','Missing link in Thomas’s life','Where was Thomas, about twenty-one on June 1? His Illinois-to-Oklahoma migration remains open.','Open question','chapter6'),
 (1892,'Musselman','Allen Musselman marries Alice Baus','Marriage reported in the family history.','Recorded','P12'),
 (1893,'Maternal','Thomas Woods settles in Bishop Township','Autumn arrival reported in his obituary. Land-run participation is unverified.','Reported','S106'),
 (1900,'Maternal','Thomas H. Wood owns a farm','June 1858 birth, Illinois-born parents and mortgage-free farm. Strong match to Thomas.','Proposed','S135'),
 (1900,'Maternal','Rosetta recorded as Daniel Ball’s daughter','Bishop Township, sheet 7B. Daniel reports England for himself and both parents.','Recorded','S122'),
 (1902,'Maternal','Thomas Woods marries Rosetta Ball','January 13 · Date reported in Thomas’s obituary.','Reported','S106'),
 (1909,'Maternal','Rosetta Ball Woods dies','July 4 and July 8 appear in different sources. Preserve the conflicting days.','Reported','chapter6'),
 (1910,'Maternal','Widowed Tom Woods with sons and nephew','Tom, Cecil G., Woodard R. and Ira Ball. The boys’ later identities need reconciliation.','Recorded','S136'),
 (1910,'Maternal','Lois Woods in Daniel Ball’s household','Recorded as niece. The census does not establish a legal adoption.','Recorded','S137'),
 (1913,'Frable & Thomann','Lewis Frable and Elizabeth Saxe','Likely marriage license, Lackawanna County, no. 1399. Parents blank in index.','Proposed','S123'),
 (1916,'Maternal','Thomas Henry Woods dies','August 27 · At E. H. Ball’s home in Fairbanks, Oklahoma.','Reported','S106'),
 (1934,'Maternal','Raymond Woods marries Ruby Riley','January 12 · Fairview, Oklahoma.','Reported','S102'),
 (1941,'Frable & Thomann','Pauline Musselman marries David Thomann','Marriage joins the Musselman and Thomann branches.','Recorded','P14'),
 (1943,'Frable & Thomann','Arthur Frable Sr. marries Margaret Davis','Marriage reported in Arthur’s obituary.','Reported','S076'),
 (1967,'Maternal','Kennith Woods marries Vicki Corbett','August 19 · Woodward, Oklahoma.','Reported','P31'),
 (1968,'Church','Arthur Frable listed as a candidate','Bible Fellowship Church conference minutes.','Recorded','S006'),
 (1969,'Church','Arthur Frable at Lehighton','Local history reports ministry in 1969–1971, with an assignment-date discrepancy in conference charts.','Recorded','S008'),
 (1971,'Church','Ordination service authorized','November 18 · Ebenezer, Bethlehem. Conference authorization survives.','Recorded','S010'),
 (1974,'Church','Harleysville pastorate vacancy begins','September 15 · Ministerial Relations Committee report.','Recorded','S214'),
 (1975,'Church','Arthur H. Frable Jr. begins at Harleysville','January 19 · Blandon resignation and Harleysville pastorate effective the same day; not the installation date.','Recorded','S214'),
 (1975,'Church','Two Arthur H. Frables on the conference roll','October 13 · Original yearbook names Junior at Harleysville and Senior at Scranton.','Recorded','S216'),
 (1978,'Church','Arthur H. Frable Jr. resigns from Harleysville','December 3 · Effective date; does not date the end of his ministry.','Recorded','S215'),
 (2026,'Research','Family archive assembled locally','Family history, church history, lineage and source archive brought together.','Recorded','stories')]
 for row in rows:add(*row)
 events.sort(key=lambda x:(x['year'],x['title']))
 h=html.escape
 cards=[]
 for i,v in enumerate(events):
  cards.append(f'<div class="time-event" data-year="{v["year"]}" data-branch="{h(v["branch"])}" data-status="{v["status"]}"><div class="time-year">{v["year"]}</div><div class="card"><small>{h(v["branch"])} · {v["status"]}</small><h3><a href="#{v["target"]}">{h(v["title"])}</a></h3><p>{h(v["detail"])}</p></div></div>')
 select=lambda id,label,values:f'<label>{label}<select id="{id}"><option value="">All</option>'+''.join(f'<option>{h(x)}</option>' for x in values)+'</select></label>'
 return '''<section id="timeline"><h2>A timeline of the family</h2><p>Explore dated events across the branches. Recorded means the event appears in a cited record or published account. It does not confirm every relationship. Proposed events remain research hypotheses. Years shown for approximate dates are estimates.</p><div class="time-controls">'''+select('time-branch','Family branch',sorted(set(x['branch'] for x in events)))+select('time-status','Evidence status',['Recorded','Reported','Proposed','Open question'])+'''<label>From year<input id="time-from" type="number" value="1500" min="1000" max="2100"></label><label>Through year<input id="time-to" type="number" value="2030" min="1000" max="2100"></label><label>Search events<input id="time-query" type="search" placeholder="Name, place or event"></label><button id="time-reset" type="button">Reset filters</button></div><p id="time-count" role="status"></p><p id="time-empty" hidden>No events match these filters. Change the dates or reset the filters.</p><div class="time-list">'''+''.join(cards)+'''</div></section>'''
CSS="""#timeline{margin:40px 0 60px}.time-controls{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;padding:20px;background:#eae4d5;border-radius:10px}.time-controls label{font:600 13px system-ui}.time-controls input,.time-controls select{width:100%;margin-top:7px;padding:10px;background:#fffdf7;border:1px solid #aaa693;border-radius:5px;font:16px system-ui}.time-event{display:grid;grid-template-columns:90px 1fr;gap:20px;border-left:3px solid #bdad8e;margin-left:20px;padding-left:20px}.time-year{font:600 22px Georgia;padding-top:25px;color:#924628}.time-event .card{border-left:4px solid #287064}.time-event[data-status="Proposed"] .card{border-left:4px dashed #ac6a30}.time-event h3{margin-top:4px}.time-event p{margin-bottom:4px}#time-count{font:600 14px system-ui}@media(max-width:650px){.time-controls{grid-template-columns:1fr 1fr}.time-event{grid-template-columns:54px 1fr;gap:9px;margin-left:0;padding-left:10px}.time-year{font-size:17px}}"""
JS="""
const timeEvents=[...document.querySelectorAll('.time-event')];
const timeControls=['time-branch','time-status','time-from','time-to','time-query'].map(id=>document.getElementById(id));
function filterTimeline(){
 const [b,s,from,to,q]=timeControls.map(x=>x.value);
 let count=0;
 for(const el of timeEvents){
 const visible=(!b||el.dataset.branch===b)&&(!s||el.dataset.status===s)&&(!from||+el.dataset.year>=+from)&&(!to||+el.dataset.year<=+to)&&el.textContent.toLowerCase().includes(q.trim().toLowerCase());
 el.hidden=!visible;if(visible)count++;
 }
 document.getElementById('time-count').textContent=count+' of '+timeEvents.length+' events';
 document.getElementById('time-empty').hidden=count!==0;
}
timeControls.forEach(c=>c.addEventListener('input',filterTimeline));
document.getElementById('time-reset').onclick=()=>{timeControls.forEach((c,i)=>c.value=i===2?'1500':i===3?'2030':'');filterTimeline()};
filterTimeline();
"""

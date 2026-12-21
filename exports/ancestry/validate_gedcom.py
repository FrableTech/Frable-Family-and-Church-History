"""Validate references, levels, reciprocal family links, and research boundaries."""
from pathlib import Path
import re,json
p=Path(__file__).parent/'Frable-Family-Research.ged'
raw=p.read_bytes();lines=raw.decode('utf-8').splitlines();records={};current=None;previous=0
for n,line in enumerate(lines,1):
 assert len(line.encode('utf-8'))<=255,(n,'line too long')
 m=re.fullmatch(r'(\d+) (?:(@[^@]+@) )?([A-Z0-9_]+)(?: (.*))?',line);assert m,(n,line)
 level,xref,tag,value=m.groups();level=int(level);assert level<=previous+1,(n,'level jump');previous=level
 if level==0:
  current=xref or tag;assert current not in records;records[current]={'tag':tag,'lines':[]}
 records[current]['lines'].append((level,tag,value))
assert records['HEAD']['tag']=='HEAD' and lines[-1]=='0 TRLR'
assert '2 VERS 5.5.1' in lines and '1 CHAR UTF-8' in lines
for id,r in records.items():
 for level,tag,value in r['lines']:
  if tag in ['SUBM','FAMC','FAMS','HUSB','WIFE','CHIL','SOUR'] and value and value.startswith('@'):
   assert value in records,(id,tag,value)
for id,r in records.items():
 if r['tag']!='FAM':continue
 assert len([x for x in r['lines'] if x[1]=='HUSB'])<=1
 assert len([x for x in r['lines'] if x[1]=='WIFE'])<=1
 for level,tag,ref in r['lines']:
  if tag in ['HUSB','WIFE','CHIL']:
   reciprocal='FAMC' if tag=='CHIL' else 'FAMS'
   assert (1,reciprocal,id) in records[ref]['lines'],(id,ref)
for id,r in records.items():
 if r['tag']!='INDI':continue
 assert len([x for x in r['lines'] if x[1]=='NAME' and x[0]==1])==1
 for level,tag,ref in r['lines']:
  if tag in ['FAMC','FAMS']:
   expected=['CHIL'] if tag=='FAMC' else ['HUSB','WIFE']
   assert any(t in expected and v==id for _,t,v in records[ref]['lines'])
for id in ['P01','P02','P03','P04','P05','P06','P07','P31']:
 assert not any(t=='FAMC' for _,t,_ in records['@'+id+'@']['lines']),id
assert not any(v=='@P18@' for _,t,v in records['@P26@']['lines'] if t=='CHIL')
# No maternal parent link is silently introduced for Rosetta through Alvira.
for r in records.values():
 if any(t=='WIFE' and v=='@P45@' for _,t,v in r['lines']):assert not any(t=='CHIL' and v=='@P37@' for _,t,v in r['lines'])
# Detect parentage cycles independently of individual ordering.
edges={id:[] for id,r in records.items() if r['tag']=='INDI'}
for r in records.values():
 if r['tag']=='FAM':
  ps=[v for _,t,v in r['lines'] if t in ['HUSB','WIFE']]
  for _,t,v in r['lines']:
   if t=='CHIL':edges[v]+=ps
visiting=set();done=set()
def visit(id):
 assert id not in visiting,'parentage cycle'
 if id in done:return
 visiting.add(id)
 for par in edges[id]:visit(par)
 visiting.remove(id);done.add(id)
for id in edges:visit(id)
result={'structural_checks':'passed','individuals':len(edges),'families':sum(r['tag']=='FAM' for r in records.values()),'sources':sum(r['tag']=='SOUR' for r in records.values()),'ancestry_upload_tested':False}
print(json.dumps(result,indent=2))

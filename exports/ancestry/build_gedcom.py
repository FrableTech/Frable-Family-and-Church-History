"""Read the existing project indexes; write only this separate export directory."""
from pathlib import Path
import csv,re,json,hashlib
ROOT=Path(__file__).resolve().parents[2]
OUT=Path(__file__).resolve().parent
people={r['ID']:r for r in csv.DictReader((ROOT/'outputs/Source/People.csv').open())}
sources={r['ID']:r for r in csv.DictReader((ROOT/'outputs/Source/Citations.csv').open())}
# Explicit name boundaries avoid interpreting married surnames as maiden names.
names={
'P01':('Peter','Mosiman'),'P02':('Jakob','Mosiman'),'P03':('Jakob','Mosiman'),
'P04':('Hans','Mosiman'),'P05':('Christen','Mosimann'),'P06':('Michell','Mosiman'),
'P07':('Jacob','Musselman'),'P08':('Jacob','Musselman'),'P09':('Christian','Musselman'),
'P10':('David','Musselman'),'P11':('Jonas','Musselman'),'P12':('Allen Brunner','Musselman'),
'P13':('P. Ward','Musselman'),'P14':('Pauline G.','Musselman'),'P15':('Elizabeth L.','Thomann'),
'P16':('Brian David','Frable'),'P17':('Arthur H.','Frable'),'P18':('Arthur H.','Frable'),
'P19':('David E.','Thomann'),'P20':('David A.','Thomann'),'P21':('William Brunner','Musselman'),
'P22':('Harvey Brunner','Musselman'),'P23':('Baird Bryan','Musselman'),'P24':('Louis','Frable'),
'P25':('Elizabeth','Sachse'),'P26':('Margaret','Davis'),'P27':('Beverly','Thomann'),
'P28':('Lucy Ann','Brunner'),'P29':('Amanda','Woods'),'P30':('Kennith Glen','Woods'),
'P31':('Vicki','Corbett'),'P32':('Raymond Willard','Woods'),'P33':('Ruby Leota','Riley'),
'P34':('George','Corbett'),'P35':('Geraldine','Lightfoot'),'P36':('Thomas Henry','Woods'),
'P37':('Rosetta C.','Ball'),'P38':('Ross Ray','Riley'),'P39':('Maude Alice','Ling'),
'P40':('Family narrator',''),'P41':('Teddy','Woods'),'P42':('Lois','Woods'),
'P43':('Thomas','Woods'),'P44':('Daniel S.','Ball'),'P45':('Alvira C.','Ball')}
females={'P14','P15','P25','P26','P28','P29','P31','P33','P35','P37','P39','P42','P45'}
unknown={'P27','P40'}
extras=[('E01','Maria','Bassler','P08','Maria Basler/Bassler. Spouse reported in published genealogy.','S002 S062'),
('E02','Elizabeth','Geissinger','P09','Spouse reported in published genealogy.','S002 S062'),
('E03','Sarah','Hiestand','P10','Spouse reported in published genealogy.','S001 S002 S062'),
('E04','Alice','Baus','P12','Spouse reported in published genealogy. Marriage year 1892.','S001 S002 S081'),
('E05','Edna Mae','Cressman','P13','Spouse reported in published genealogy.','S001 S002 S083')]
for id,giv,sur,spouse,note,refs in extras:
 names[id]=(giv,sur);people[id]={'ID':id,'Name':giv+' '+sur,'Parent line':'—','Evidence and notes':note,'Source IDs':refs};females.add(id)
# Reported or disputed links are retained in notes rather than exported as parentage.
held={id:people[id]['Parent line'] for id in ['P02','P03','P04','P05','P06','P07','P31']}
parents={id:re.findall(r'P\d+',r['Parent line']) for id,r in people.items()}
for id in held:parents[id]=[]
spouses=[('P11','P28'),('P14','P19'),('P15','P18'),('P16','P29'),('P17','P26'),('P24','P25'),('P30','P31'),('P32','P33'),('P34','P35'),('P36','P37'),('P38','P39'),('P44','P45')]+[(spouse,id) for id,_,_,spouse,_,_ in extras]
# Additional mothers come from the same explicitly reported spouse/child accounts.
for child,mother in [('P09','E01'),('P10','E02'),('P11','E03'),('P13','E04'),('P14','E05')]:parents[child].append(mother)
families={}
def family(ids):
 key=tuple(sorted(ids))
 if key not in families:families[key]={'id':'F'+str(len(families)+1),'parents':list(ids),'children':[]}
 return families[key]
for a,b in spouses:family([a,b])
for child,ps in parents.items():
 if ps:family(ps)['children'].append(child)
lines=[]
def emit(level,tag,value=''):
 # Keep physical lines comfortably within GEDCOM 5.5.1's 255-byte limit.
 value=str(value).replace('@','@@') if not re.fullmatch(r'@(?:P\d+|E\d+|S\d+|F\d+|SUB1)@',str(value)) else str(value)
 parts=value.splitlines() or ['']
 for j,part in enumerate(parts):
  chunks=[part[k:k+100] for k in range(0,len(part),100)] or ['']
  for k,chunk in enumerate(chunks):
   lv,t=(level,tag) if j==0 and k==0 else (level+1,'CONT' if k==0 else 'CONC')
   lines.append(f'{lv} {t}'+(' '+chunk if chunk else ''))
def cite(refs,level=1):
 for ref in sorted(set(re.findall(r'S\d+',refs))):
  assert ref in sources
  emit(level,'SOUR',f'@{ref}@')
  emit(level+1,'PAGE','Project source '+ref+'; consult cited source for evidence and limitations.')
emit(0,'HEAD');emit(1,'SOUR','FRABLE_PROJECT');emit(2,'VERS','1.0');emit(2,'NAME','Frable Family and Church History separate export')
emit(1,'SUBM','@SUB1@');emit(1,'FILE','Frable-Family-Research.ged');emit(1,'GEDC');emit(2,'VERS','5.5.1');emit(2,'FORM','LINEAGE-LINKED');emit(1,'CHAR','UTF-8')
emit(1,'NOTE','Research export. Proposed European links are disconnected. Consult individual notes before merging. Unknown dates and unnamed parents are not invented. Source references do not certify every statement.')
lines+=['0 @SUB1@ SUBM','1 NAME Frable Family History Project']
used=set()
for id,r in people.items():
 lines.append(f'0 @{id}@ INDI');giv,sur=names[id];emit(1,'NAME',giv+(f' /{sur}/' if sur else ''));emit(2,'GIVN',giv)
 if sur:emit(2,'SURN',sur)
 if id in ['P17','P18']:emit(2,'NSFX','Sr.' if id=='P17' else 'Jr.')
 if id=='P15':emit(2,'NICK','Betty Lou')
 if id not in unknown:emit(1,'SEX','F' if id in females else 'M')
 emit(1,'REFN',id);emit(2,'TYPE','Frable project ID')
 note=r['Evidence and notes'];emit(1,'NOTE','Original catalog name: '+r['Name']+'. '+note)
 if id in held:emit(1,'NOTE','UNPROVED RELATIONSHIP OMITTED FROM TREE: indexed parent candidate(s) '+held[id]+'. Preserved as research only.')
 if id in ['P01','P02','P03','P04','P05','P06']:emit(1,'NOTE','UNCONNECTED EUROPEAN RESEARCH CANDIDATE. Not a proven ancestor. Original family position and namesakes are described in project notes.')
 if id=='P07':
  emit(1,'NOTE','Arrival unresolved: by1724 settlement and1743 immigration are conflicting reports. Secondary1730 road and1734 naturalization petition leads require identity checks. Later1769 and1785 passengers are not assigned to this Jacob. Anna as sister of Jacob versus Anna Landis as his wife is unresolved.')
  r['Source IDs']+=' S199 S200 S201 S202 S212 S191 S192'
 if id in ['P26','P45']:emit(1,'NOTE','PROPOSED MOTHERHOOD NOT EXPORTED. Marriage is retained separately. No mother-child link established here.')
 if id=='P45':emit(1,'NOTE','Birth surname not established. Ball is the known married surname. Conflicting1830/1833 birth years remain in notes, not a precise birth event.')
 if id=='P42':emit(1,'NOTE','Adoption by D.C. Ball is reported, not established by an adoption record. No adoptive family link exported.')
 m=re.match(r'(\d{4})–(\d{4})\.',note)
 if m:
  for tag,date in [('BIRT',m[1]),('DEAT',m[2])]:emit(1,tag);emit(2,'DATE',date);cite(r['Source IDs'],2)
 if id=='P01':emit(1,'BIRT');emit(2,'DATE','ABT 1520');emit(2,'NOTE','Proposed approximate date only. Lauperswil origin is unverified.');cite(r['Source IDs'],2)
 if id=='P44':
  emit(1,'BIRT');emit(2,'DATE','FEB 1819');emit(2,'PLAC','England');cite(r['Source IDs'],2)
  emit(1,'DEAT');emit(2,'DATE','1908');cite('S112',2)
 if id=='P43':
  for tag in ['BIRT','DEAT']:emit(1,tag);emit(2,'DATE','23 MAR 1909');cite(r['Source IDs'],2)
 if id=='P13':emit(1,'DEAT');emit(2,'DATE','1958');cite(r['Source IDs'],2)
 if id=='P45':emit(1,'DEAT');emit(2,'DATE','1912');cite('S112',2)
 for fam in families.values():
  if id in fam['parents']:emit(1,'FAMS','@'+fam['id']+'@')
  if id in fam['children']:emit(1,'FAMC','@'+fam['id']+'@')
 cite(r['Source IDs']);used.update(re.findall(r'S\d+',r['Source IDs']))
for fam in families.values():
 lines.append('0 @'+fam['id']+'@ FAM')
 for par in fam['parents']:emit(1,'WIFE' if par in females else 'HUSB',f'@{par}@')
 for child in fam['children']:emit(1,'CHIL',f'@{child}@')
 emit(1,'NOTE','Relationships follow project family accounts or explicit testimony. Consult individual citations. This is not a statement that every link has original-record proof.')
for ref in sorted(used):
 r=sources[ref];lines.append(f'0 @{ref}@ SOUR');emit(1,'TITL',r['Source']);emit(1,'REFN',ref)
 if r['URL']:emit(1,'NOTE','Online source: '+r['URL'])
 emit(1,'NOTE','Project source '+ref+'. Local originals and additional research remain in the separate website repository. No media embedded.')
emit(0,'TRLR')
file=OUT/'Frable-Family-Research.ged';file.write_bytes(('\r\n'.join(lines)+'\r\n').encode('utf-8'))
with (OUT/'People-Mapping.csv').open('w') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['Project ID','Catalog name','Export name','Parent links withheld'])
 for id,r in people.items():w.writerow([id,r['Name'],' '.join(names[id]),held.get(id,'')])
print(json.dumps({'people':len(people),'families':len(families),'sources':len(used),'bytes':file.stat().st_size}))

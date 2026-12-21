"""Produce a copy beginning with the connected family, preserving every record."""
from pathlib import Path
import re,collections,hashlib,json
p=Path(__file__).parent
source=p/'Frable-Family-Research.ged'
text=source.read_text()
records=re.findall(r'^0 .*?(?=^0 |\Z)',text,re.M|re.S)
individuals={re.search(r'^0 (@[^@]+@) INDI',r)[1]:r for r in records if re.match(r'^0 @[^@]+@ INDI',r)}
# Begin with the narrator and the two parental branches. Remaining people follow.
order=['P40','P16','P29','P15','P18','P30','P31']
ordered=[individuals['@'+id+'@'] for id in order]
ordered += [r for id,r in individuals.items() if id not in {'@'+i+'@' for i in order}]
head=[r for r in records if r.startswith('0 HEAD') or re.match(r'^0 @[^@]+@ SUBM',r)]
rest=[r for r in records if not r.startswith('0 HEAD') and not re.match(r'^0 @[^@]+@ (INDI|SUBM)',r)]
new=''.join(head+ordered+rest)
new=new.replace('1 FILE Frable-Family-Research.ged','1 FILE Frable-Family-Connected-First.ged')
file=p/'Frable-Family-Connected-First.ged';file.write_bytes(new.replace('\n','\r\n').encode('utf-8'))
# The only change inside any record is the header's FILE value. All records survive.
normalize=lambda s:s.replace('Frable-Family-Connected-First.ged','Frable-Family-Research.ged')
assert collections.Counter(normalize(r) for r in re.findall(r'^0 .*?(?=^0 |\Z)',new,re.M|re.S))==collections.Counter(records)
assert len(individuals)==50 and ordered[0].startswith('0 @P40@ INDI')
print('50 individuals preserved; all family and source records unchanged. First profile is Family narrator.')
f=p/'SHA256.json';data=json.loads(f.read_text());data[file.name]=hashlib.sha256(file.read_bytes()).hexdigest();data[Path(__file__).name]=hashlib.sha256(Path(__file__).read_bytes()).hexdigest();f.write_text(json.dumps(data,indent=2)+'\n')

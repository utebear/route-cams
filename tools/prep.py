import json,re,sys
from collections import defaultdict
c=json.load(open(sys.argv[1]))
DIRS={"NB":"Northbound","SB":"Southbound","EB":"Eastbound","WB":"Westbound","N":"North view","S":"South view","E":"East view","W":"West view"}
def clean(x):
    s,n,img=x['state'],x['name'],x['img']
    d=''
    if s=='WA':
        m=re.match(r'MP ([\d.]+):?\s*(.*)',n)
        place=m.group(2).strip(' ,') or 'Milepost '+m.group(1); d='MP '+m.group(1)
        place=re.sub(r'\s+',' ',place)
    elif s=='OR':
        place=re.sub(r'^(Idaho - )?(RampGate )?I-8[24]( Washington)?( (EB|WB))? (at|At) ','',n)
        if n.startswith('RampGate'): place='Ramp gate, '+place
        if n.startswith('Idaho'): place+=' (Idaho)'
        f=img.split('/')[-1].replace('%20',' ')
        m=re.search(r'(?:\b|\d)(EB|WB|NB|SB|E|W|N|S)(?: MP[\d.]+)?_pid',f)
        if m and not re.search(r'\b(EB|WB)$',place): d=DIRS[m.group(1)]
    elif s=='ID':
        place=re.sub(r'^D\d+ I-84 [\d.]+ (.*?)( \d{3,4})?$',r'\1',n)
        place=re.sub(r'^I-84 (\+ |& )?','',place).replace(' (N/A)','').rstrip('.')
    else:
        dm=re.search(r'\b(NB|SB|EB|WB)\b',n); mm=re.search(r'(?:MP|Milepost) ?([\d.]+)',n)
        if '@' in n:
            left,right=n.split('@',1)
            right=re.sub(r'\s*/\s*MP [\d.]+','',right)
            right=re.sub(r',\s*[A-Z]{2,3}( \(Tunnel\))?$',lambda m:' (tunnel)' if m.group(1) else '',right.strip()).strip(' /')
            left=re.sub(r'\b(I-\d+|SR-\d+|NB|SB|EB|WB|RWIS|Off-ramp)\b','',left)
            left=re.sub(r'\s*/\s*',' ',left).strip(' /')
            place=(left+' · '+right) if left else right
        else: place=re.sub(r'^I-\d+ ','',n)
        parts=[DIRS[dm.group(1)]] if dm else []
        if mm and 'Milepost' not in place: parts.append('MP '+mm.group(1))
        d=' · '.join(parts)
    return place.strip(),d
rows=[]
for x in c:
    p,d=clean(x); rows.append(dict(x,place=p,detail=d))
g=defaultdict(list)
for r in rows: g[(r['state'],r['place'],r['detail'])].append(r)
for k,v in g.items():
    if len(v)>1:
        for i,r in enumerate(v): r['detail']=(r['detail']+' · ' if r['detail'] else '')+f'view {i+1}'
segs=[]
for r in rows:
    if r['seg'] not in segs: segs.append(r['seg'])
PRE=[("WA","Snoqualmie Summit"),("WA","Hyak"),("WA","Easton"),("WA","Elk Heights"),("WA","Manastash"),("WA","Union Gap"),("WA","Prosser"),
     ("OR","Cabbage Hill - Deadman Pass"),("OR","Meacham"),("OR","Ladd Creek Summit"),("OR","North Powder"),("OR","Farewell Bend"),
     ("ID","Black Canyon"),("ID","Wye"),("ID","Hammett Hill"),("ID","Glenns Ferry"),("ID","Juniper"),
     ("UT","Milepost 34"),("UT","800 N"),("UT","29th St"),("UT","Parrish Ln"),("UT","North Temple"),
     ("UT","Mouth of Parleys Canyon"),("UT","Chain Up Area East"),("UT","Parleys Summit"),("UT","Kimball Jct"),("UT","Kearns Blvd")]
pre=[]
for st,sub in PRE:
    cand=[r for r in rows if r['state']==st]
    m=[r for r in cand if r['place']==sub] or [r for r in cand if r['place'].startswith(sub)] or [r for r in cand if sub in r['place']]
    if not m: print("MISSING preset",st,sub); continue
    pre.append(m[0]['img'])
data=dict(segs=segs,pre=pre,cams=[[r['state'],r['road'],r['place'],r['detail'],r['img'],segs.index(r['seg'])] for r in rows])
s=json.dumps(data,separators=(',',':'))
tpl=open(sys.argv[2]).read()
open(sys.argv[3],'w').write(tpl.replace('/*DATA*/null',s))
print(len(rows),len(pre),len(s))
for r in rows[::9]: print(r['state'],r['road'],'|',r['place'],'|',r['detail'])

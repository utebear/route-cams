# Drop duplicate images and cameras off the route's ends (I-405/I-90 in WA, I-15/I-80/SR-224 in UT).
import json,re,sys
c=json.load(open(sys.argv[1]));out=[];seen=set()
for x in c:
    if x['img'] in seen: continue
    seen.add(x['img'])
    if x['state']=='WA':
        m=re.search(r'MP ([\d.]+)',x['name']); mp=float(m.group(1)) if m else None
        if mp is None: continue
        if x['road']=='I-405' and not (10.5<=mp<=23.7): continue
        if x['road']=='I-90' and not (10<=mp<=110.5): continue
        x['name']=re.sub(r'^I-\d+ (at|@|At) ','',x['name']).strip().rstrip(':')
    if x['state']=='UT':
        m=re.search(r'MP ([\d.]+)',x['name']); mp=float(m.group(1)) if m else None
        if x['road']=='I-15' and mp is not None and mp<305.2: continue   # I-15 south of the I-80 split
        if x['road']=='I-80' and mp is not None and mp>144.5: continue   # I-80 east of Kimball Junction
        if x['lat']<40.64: continue                                       # beyond Park City
    out.append(x)
json.dump(out,open(sys.argv[2],'w'))
print(len(out))

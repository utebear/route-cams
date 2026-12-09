# Drop duplicate images and I-405/I-90 cameras outside the Woodinville-to-Ellensburg stretch.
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
    out.append(x)
json.dump(out,open(sys.argv[2],'w'))
print(len(out))

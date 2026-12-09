import json,re,math,sys
D=sys.argv[1]
# Route polyline: (lat,lon,road,segment label)
R=[
(47.758,-122.186,"I-405","Woodinville & Eastside"),(47.735,-122.183,"I-405",None),(47.700,-122.181,"I-405",None),(47.672,-122.184,"I-405",None),
(47.640,-122.186,"I-405",None),(47.615,-122.190,"I-405",None),(47.590,-122.188,"I-405",None),(47.578,-122.180,"I-90",None),
(47.565,-122.110,"I-90","Issaquah to Snoqualmie Pass"),(47.540,-122.040,"I-90",None),(47.520,-121.940,"I-90",None),(47.493,-121.790,"I-90",None),
(47.460,-121.680,"I-90",None),(47.430,-121.580,"I-90",None),(47.405,-121.480,"I-90",None),(47.395,-121.410,"I-90",None),
(47.330,-121.330,"I-90","Pass to Ellensburg"),(47.255,-121.190,"I-90",None),(47.200,-121.050,"I-90",None),(47.190,-120.940,"I-90",None),
(47.140,-120.790,"I-90",None),(47.040,-120.640,"I-90",None),(46.975,-120.540,"I-82",None),
(46.880,-120.470,"I-82","Ellensburg to Yakima"),(46.760,-120.450,"I-82",None),(46.680,-120.510,"I-82",None),(46.610,-120.495,"I-82",None),
(46.560,-120.470,"I-82","Yakima Valley & Tri-Cities"),(46.470,-120.360,"I-82",None),(46.400,-120.250,"I-82",None),(46.320,-120.020,"I-82",None),
(46.230,-119.790,"I-82",None),(46.255,-119.490,"I-82",None),(46.240,-119.300,"I-82",None),(46.180,-119.200,"I-82",None),
(46.050,-119.270,"I-82",None),(45.930,-119.330,"I-82",None),(45.860,-119.300,"I-84",None),
(45.780,-119.200,"I-84","Hermiston to La Grande"),(45.700,-119.000,"I-84",None),(45.670,-118.800,"I-84",None),(45.640,-118.640,"I-84",None),
(45.600,-118.540,"I-84",None),(45.520,-118.420,"I-84",None),(45.460,-118.300,"I-84",None),(45.400,-118.200,"I-84",None),(45.330,-118.080,"I-84",None),
(45.250,-118.000,"I-84","La Grande to Ontario"),(45.150,-117.960,"I-84",None),(45.030,-117.920,"I-84",None),(44.900,-117.870,"I-84",None),
(44.780,-117.820,"I-84",None),(44.680,-117.650,"I-84",None),(44.590,-117.470,"I-84",None),(44.450,-117.330,"I-84",None),(44.350,-117.260,"I-84",None),
(44.300,-117.200,"I-84",None),(44.180,-117.060,"I-84",None),(44.040,-116.960,"I-84",None),
(43.980,-116.910,"I-84","Ontario to Boise"),(43.870,-116.820,"I-84",None),(43.740,-116.740,"I-84",None),(43.660,-116.680,"I-84",None),
(43.600,-116.570,"I-84",None),(43.590,-116.420,"I-84",None),(43.570,-116.270,"I-84",None),(43.540,-116.160,"I-84",None),
(43.450,-116.020,"I-84","Boise to Twin Falls"),(43.300,-115.850,"I-84",None),(43.140,-115.700,"I-84",None),(43.000,-115.450,"I-84",None),
(42.950,-115.300,"I-84",None),(42.920,-115.050,"I-84",None),(42.880,-114.850,"I-84",None),(42.760,-114.620,"I-84",None),(42.700,-114.450,"I-84",None),
(42.640,-114.200,"I-84","Twin Falls to Utah line"),(42.580,-113.950,"I-84",None),(42.550,-113.780,"I-84",None),(42.530,-113.600,"I-84",None),
(42.500,-113.450,"I-84",None),(42.300,-113.250,"I-84",None),(42.150,-113.050,"I-84",None),(42.000,-112.800,"I-84",None),
(41.960,-112.700,"I-84","Snowville to Ogden"),(41.850,-112.450,"I-84",None),(41.730,-112.250,"I-84",None),(41.700,-112.160,"I-15",None),
(41.600,-112.080,"I-15",None),(41.500,-112.030,"I-15",None),(41.400,-112.030,"I-15",None),(41.300,-112.010,"I-15",None),(41.220,-111.990,"I-15",None),
(41.140,-111.980,"I-15","Ogden to Salt Lake City"),(41.060,-111.960,"I-15",None),(40.980,-111.900,"I-15",None),(40.900,-111.890,"I-15",None),
(40.830,-111.910,"I-15",None),(40.770,-111.905,"I-15",None),(40.750,-111.905,"I-15",None),(40.725,-111.905,"I-80",None),
(40.718,-111.880,"I-80","Salt Lake City to Parleys Summit"),(40.720,-111.857,"I-80",None),(40.716,-111.833,"I-80",None),(40.711,-111.800,"I-80",None),
(40.720,-111.777,"I-80",None),(40.733,-111.755,"I-80",None),(40.742,-111.733,"I-80",None),(40.749,-111.710,"I-80",None),(40.744,-111.690,"I-80",None),
(40.741,-111.668,"I-80",None),(40.746,-111.645,"I-80",None),(40.753,-111.615,"I-80",None),
(40.749,-111.600,"I-80","Parleys Summit to Park City"),(40.756,-111.587,"I-80",None),(40.754,-111.572,"I-80",None),(40.743,-111.562,"I-80",None),
(40.735,-111.554,"I-80",None),(40.727,-111.543,"SR-224",None),(40.722,-111.544,"SR-224",None),(40.709,-111.545,"SR-224",None),(40.688,-111.544,"SR-224",None),
(40.676,-111.520,"SR-224",None),(40.668,-111.515,"SR-224",None),(40.660,-111.509,"SR-224",None),(40.656,-111.505,"SR-224",None),(40.646,-111.495,"SR-224",None),
]
lab=None
for i,p in enumerate(R):
    if p[3]: lab=p[3]
    R[i]=(p[0],p[1],p[2],lab)
def xy(lat,lon): return (lon*math.cos(math.radians(45))*111.32, lat*110.57)
P=[xy(a,b) for a,b,_,_ in R]
cum=[0]
for i in range(1,len(P)): cum.append(cum[-1]+math.dist(P[i-1],P[i]))
def near(lat,lon):
    q=xy(lat,lon);best=(1e9,0,0)
    for i in range(len(P)-1):
        a,b=P[i],P[i+1];dx,dy=b[0]-a[0],b[1]-a[1];L=dx*dx+dy*dy
        t=max(0,min(1,((q[0]-a[0])*dx+(q[1]-a[1])*dy)/L)) if L else 0
        d=math.dist(q,(a[0]+t*dx,a[1]+t*dy))
        if d<best[0]: best=(d,cum[i]+t*math.sqrt(L),i)
    return best
cams=[]
def add(state,road,name,lat,lon,img,src):
    road=road.upper().strip().replace(" ","-")
    if re.fullmatch(r"I\d+",road): road=road.replace("I","I-",1)
    if road not in ("I-405","I-90","I-82","I-84","I-15","I-80","SR-224"): return
    d,km,i=near(lat,lon)
    if d>4: return
    # road must match one of the two endpoints of the nearest segment
    if road not in (R[i][2],R[i+1][2]) and not (road=="I-15" and R[i][2]=="I-84"): return
    cams.append(dict(state=state,road=road,name=name.strip(),lat=round(lat,5),lon=round(lon,5),img=img,km=round(km,1),seg=R[i][3],src=src))
# WA
s=open(f"{D}/wa_cams2.js",encoding="utf-8-sig").read()
for pm in re.findall(r"<Placemark.*?</Placemark>",s,re.S):
    nm=re.search(r"<name><!\[CDATA\[(.*?)\]\]>",pm).group(1)
    img=re.search(r'src="([^"]+)"',pm).group(1)
    lon,lat=map(float,re.search(r"<coordinates>([^<]+)",pm).group(1).split(",")[:2])
    m=re.match(r"(I-\d+)",nm)
    if m: add("WA",m.group(1),nm,lat,lon,img,"WSDOT")
# OR
for f in json.load(open(f"{D}/or_inv.js"))["features"]:
    a=f["attributes"]
    add("OR",a["route"].strip(),a["title"],a["latitude"],a["longitude"],"https://tripcheck.com/RoadCams/cams/"+a["filename"].replace(" ","%20"),"ODOT TripCheck")
# ID / UT
for st,fn,host,src in (("ID","id_all.json","511.idaho.gov","Idaho 511"),("UT","ut_all.json","udottraffic.utah.gov","UDOT")):
    for r in json.load(open(f"{D}/{fn}")):
        m=re.search(r"POINT \(([-\d.]+) ([-\d.]+)\)",r["latLng"]["geography"]["wellKnownText"])
        lon,lat=float(m.group(1)),float(m.group(2))
        for im in r["images"]:
            if im.get("disabled") or im.get("blocked"): continue
            nm=r["location"] or im.get("description") or ""
            if len(r["images"])>1 and im.get("description"): nm=f'{r["location"]} ({im["description"]})'
            add(st,r["roadway"] or "",nm,lat,lon,f"https://{host}{im['imageUrl']}",src)
cams.sort(key=lambda c:c["km"])
for i,c in enumerate(cams): c["id"]=f'{c["state"].lower()}{i}'
json.dump(cams,open(sys.argv[2],"w"),indent=0)
from collections import Counter
print(len(cams)); print(Counter((c["seg"]) for c in cams)); print(Counter(c["state"] for c in cams))
print("route km",round(cum[-1]))

import json,sys,urllib.request,urllib.parse
host,out=sys.argv[1],sys.argv[2]
allrows=[];start=0
while True:
    q={"columns":[{"data":None,"name":""},{"name":"sortOrder","s":True},{"name":"roadway","s":True}],"order":[{"column":1,"dir":"asc"},{"column":2,"dir":"asc"}],"start":start,"length":100,"search":{"value":""}}
    url=f"https://{host}/List/GetData/Cameras?"+urllib.parse.urlencode({"query":json.dumps(q),"lang":"en-US"})
    d=json.load(urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"}),timeout=60))
    allrows+=d["data"]; start+=100
    if start>=d["recordsTotal"] or not d["data"]: break
print(host,len(allrows),d["recordsTotal"])
json.dump(allrows,open(out,"w"))

import json, sys, time, urllib.request
TOK="b1976749-8a53-4f49-bf04-cafa2a3458c1"
def q(query, **v):
    r=urllib.request.Request("http://127.0.0.1:8080/graphql", json.dumps({"query":query,"variables":v}).encode(),
        {"Content-Type":"application/json","Authorization":"Bearer "+TOK})
    d=json.load(urllib.request.urlopen(r,timeout=60))
    if d.get("errors"): raise SystemExit("GraphQL error: "+json.dumps(d["errors"])[:1500])
    return d["data"]
print(q("{about{version dependencies{name version}}}"))
for i in range(100):
    q("mutation($i:MalwareAddInput!){malwareAdd(input:$i){id}}", i={"name":f"ev-malware-{i}"})
n=0
for _ in range(30):
    n=q('{malwares(search:"ev-malware",first:1){pageInfo{globalCount}}}')["malwares"]["pageInfo"]["globalCount"]
    if n>=100: break
    time.sleep(2)
print("malware created and found:", n)
loc=0
for _ in range(60):
    loc=q("{locations(first:1){pageInfo{globalCount}}}")["locations"]["pageInfo"]["globalCount"]
    if loc>=100: break
    time.sleep(5)
print("locations imported by the connector through the worker:", loc)
sys.exit(0 if n==100 and loc>=100 else 1)

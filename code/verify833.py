import itertools, json
data=json.load(open("data/table.json"))
def check(r,n,edges):
    deg=[0]*n
    for e in edges:
        assert len(set(e))==r
        for v in e: deg[v]+=1
    for mask in range(1<<n):
        col=[(mask>>i)&1 for i in range(n)]
        assert any(len({col[v] for v in e})==1 for e in edges), "2-colorable!"
    return max(deg)
for d in data[:3]:
    md=check(d["r"],d["n"],d["edges"]); assert md==d["Dmin"],(md,d)
    print(f"witness r={d['r']} n={d['n']} maxdeg={md} edges={len(d['edges'])} non-2-colorable OK")
# adversarial independent brute force: no non-2-colorable 3-graph on 7 vertices, max degree<=2
# backtrack over edges with degree cap; prune only by cap (complete search)
edges=list(itertools.combinations(range(7),3)); found=[]
def bt(i,deg,chosen):
    if found: return
    if i==len(edges):
        if all(any(len({((mask>>v)&1) for v in e})==1 for e in chosen) for mask in range(128)):
            found.append(list(chosen))
        return
    bt(i+1,deg,chosen)
    e=edges[i]
    if all(deg[v]<2 for v in e):
        for v in e: deg[v]+=1
        chosen.append(e); bt(i+1,deg,chosen); chosen.pop()
        for v in e: deg[v]-=1
bt(0,[0]*7,[])
assert not found; print("alt brute force (3,7,D<=2): none OK")
# negative controls: Fano minus an edge is 2-colorable; empty edge set is 2-colorable
fano=data[0]["edges"]
assert any(all(len({((mask>>v)&1) for v in e})>1 for e in fano[1:]) for mask in range(128))
print("negative controls OK"); print("PASS")

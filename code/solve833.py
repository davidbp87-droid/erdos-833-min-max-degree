import itertools, json, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy import sparse

def model(r,n,D=None):
    edges=list(itertools.combinations(range(n),r)); mm=len(edges)
    nv=mm if D is not None else mm+1
    rows=[];lb=[];ub=[]
    for v in range(n):
        row=np.zeros(nv)
        for j,e in enumerate(edges):
            if v in e: row[j]=1
        if D is None: row[-1]=-1; rows.append(row);lb.append(-np.inf);ub.append(0)
        else: rows.append(row);lb.append(0);ub.append(D)
    for mask in range(1<<(n-1)):
        col=[0]+[(mask>>(i-1))&1 for i in range(1,n)]; row=np.zeros(nv)
        for j,e in enumerate(edges):
            if len({col[v] for v in e})==1: row[j]=1
        rows.append(row);lb.append(1);ub.append(np.inf)
    c=np.zeros(nv)
    if D is None: c[-1]=1
    hi=np.ones(nv); 
    if D is None: hi[-1]=40
    t0=time.time()
    res=milp(c,integrality=np.ones(nv),bounds=Bounds(np.zeros(nv),hi),
        constraints=LinearConstraint(sparse.csr_matrix(np.array(rows)),np.array(lb),np.array(ub)),
        options={'time_limit':300,'mip_rel_gap':0})
    wit=[list(edges[j]) for j in range(mm) if res.x is not None and res.x[j]>0.5]
    return {"r":r,"n":n,"D_cap":D,"status":int(res.status),
            "Dmin":(round(float(res.fun)) if D is None and res.fun is not None else None),
            "edges":wit,"seconds":round(time.time()-t0,2)}

out=[]
for r,n in [(3,7),(4,8),(4,9)]:
    d=model(r,n); print(d["r"],d["n"],"Dmin",d["Dmin"],"status",d["status"],d["seconds"],"s",flush=True); out.append(d)
for r,n,D in [(3,10,2),(4,11,3),(5,11,4)]:
    d=model(r,n,D); print(r,n,"D<=",D,"status",d["status"],d["seconds"],"s",flush=True); out.append(d)
json.dump(out,open("data/table.json","w"),indent=1)
assert [d["Dmin"] for d in out[:3]]==[3,18,12]
assert all(d["status"]==2 for d in out[3:])  # HiGHS infeasible
print("PASS")

"""GÉNESIS DIG 0.8 — evolución autónoma de unidades descendientes.
Autor: José María Pérez Rodríguez (JMPR).
Reproduce 0.7, extrae solo descendientes y continúa sin progenitoras.
Dependencias: numpy, matplotlib. Modelo exploratorio, no ley física.
"""
from pathlib import Path
import json
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

OUT=Path("."); SEED=20261202; rng=np.random.default_rng(SEED)
L,NG=10.,100; xg=np.linspace(0,L,NG); X,Y=np.meshgrid(xg,xg); dx=L/(NG-1)
dt,steps=.012,1800; D,gamma=.075,.12
memory_gain,memory_decay=.16,.025; source_gain,sigma=.34,.34
units=[]; q=[]; emission=[]; response=[]; mobility=[]; lineage=[]; blocks=[]
for sid in range(7):
    center=rng.uniform(1.2,8.8,2); n=int(rng.integers(3,6))
    pts=np.clip(center+rng.normal(0,.22,(n,2)),.15,L-.15)
    q0=float(rng.uniform(-.55,.75))
    for p in pts: units.append(p); q.append(q0)
    b=rng.uniform(.25,.65,(n,n)); b=(b+b.T)/2; np.fill_diagonal(b,0); blocks.append(b)
    mob=float(rng.uniform(.025,.065)); resp=float(rng.uniform(.18,.32)); emit=float(rng.uniform(.75,1.15))
    for _ in range(n):
        emission.append(emit); response.append(resp); mobility.append(mob); lineage.append(sid)
units=np.asarray(units,float); q=np.asarray(q); emission=np.asarray(emission)
response=np.asarray(response); mobility=np.asarray(mobility); lineage=np.asarray(lineage,int)
N0=len(units); R=np.zeros((100,100)); k=0
for b in blocks:
    n=len(b); R[k:k+n,k:k+n]=b; k+=n
phi=np.zeros((NG,NG)); memory=np.zeros_like(phi); daughter=np.zeros(N0,bool)
def lap(a):
    p=np.pad(a,1,mode="edge")
    return p[1:-1,2:]+p[1:-1,:-2]+p[2:,1:-1]+p[:-2,1:-1]-4*a
def sample(a,p):
    ix=np.clip(np.rint(p[:,0]/L*(NG-1)).astype(int),0,NG-1)
    iy=np.clip(np.rint(p[:,1]/L*(NG-1)).astype(int),0,NG-1)
    return a[iy,ix]
def grad(a,p):
    gy,gx=np.gradient(a,dx,dx)
    ix=np.clip(np.rint(p[:,0]/L*(NG-1)).astype(int),0,NG-1)
    iy=np.clip(np.rint(p[:,1]/L*(NG-1)).astype(int),0,NG-1)
    return np.c_[gx[iy,ix],gy[iy,ix]]
def source(p,s):
    z=np.zeros_like(phi)
    for xy,v in zip(p,s): z+=v*np.exp(-((X-xy[0])**2+(Y-xy[1])**2)/(2*sigma**2))
    return z
def comps(mat,threshold=.16):
    n=len(mat); seen=set(); out=[]
    for root in range(n):
        if root in seen: continue
        stack=[root]; seen.add(root); c=[]
        while stack:
            u=stack.pop(); c.append(u)
            for v in np.where(mat[u]>=threshold)[0]:
                if int(v) not in seen: seen.add(int(v)); stack.append(int(v))
        out.append(c)
    return out
# Fase de reproducción 0.7; se conserva el campo y se marca cada nacimiento.
for step in range(steps+1):
    n=len(units); org=R[:n,:n].sum(axis=1)/max(1,n-1)
    total=source(units,source_gain*emission*q*(.25+.75*org))
    memory+=dt*(.22*total-memory_decay*memory)
    phi+=dt*(D*lap(phi)/dx**2-gamma*phi+total+memory_gain*memory)
    memory=np.clip(memory,-3,3); phi=np.clip(phi,-4,4)
    e=sample(phi,units); q=np.clip(q+dt*(-.10*q+response*np.tanh(e)),-1.5,1.5)
    units=np.clip(units+dt*(mobility[:,None]*grad(phi,units)+.06*(units.mean(0)-units)),.12,L-.12)
    if n>1:
        dist=np.linalg.norm(units[:,None]-units[None,:],axis=2)
        compat=np.exp(-np.abs(np.tanh(e[:,None])-np.tanh(e[None,:])))
        target=np.exp(-dist/.58)*compat
        R[:n,:n]+=dt*(.055*target*(1-R[:n,:n])-.025*(1-target)*R[:n,:n]-.002*R[:n,:n])
        np.fill_diagonal(R[:n,:n],0); R[:n,:n]=np.clip(R[:n,:n],0,1)
    if n<100:
        eligible=np.where(q*np.tanh(e)>.22)[0]
        if len(eligible) and rng.random()<.045:
            p=int(rng.choice(eligible))
            units=np.vstack((units,np.clip(units[p]+rng.normal(0,.24,2),.12,L-.12)))
            q=np.append(q,np.clip(q[p]+rng.normal(0,.06),-1.5,1.5))
            emission=np.append(emission,np.clip(emission[p]*rng.normal(1,.04),.5,1.4))
            response=np.append(response,np.clip(response[p]*rng.normal(1,.04),.12,.4))
            mobility=np.append(mobility,np.clip(mobility[p]*rng.normal(1,.05),.015,.08))
            lineage=np.append(lineage,lineage[p]); daughter=np.append(daughter,True)
            R[n,:n]=R[:n,n]=0; R[n,p]=R[p,n]=.28
# Retirar todas las progenitoras y sus enlaces; conservar solo hijas + campo/memoria.
idx=np.where(daughter)[0]
units=units[idx].copy(); q=q[idx].copy(); emission=emission[idx].copy()
response=response[idx].copy(); mobility=mobility[idx].copy(); lineage=lineage[idx].copy()
R=R[np.ix_(idx,idx)].copy(); np.fill_diagonal(R,0); n=len(units)
phi_extract=phi.copy(); memory_extract=memory.copy()
initial_clusters=len(comps(R)); frames=[]
# Fase autónoma: no se reproduce; las relaciones y el campo siguen evolucionando.
for step in range(steps+1):
    org=R.sum(axis=1)/max(1,n-1)
    total=source(units,source_gain*emission*q*(.25+.75*org))
    memory+=dt*(.22*total-memory_decay*memory)
    phi+=dt*(D*lap(phi)/dx**2-gamma*phi+total+memory_gain*memory)
    memory=np.clip(memory,-3,3); phi=np.clip(phi,-4,4)
    e=sample(phi,units); q=np.clip(q+dt*(-.10*q+response*np.tanh(e)),-1.5,1.5)
    units=np.clip(units+dt*(mobility[:,None]*grad(phi,units)+.06*(units.mean(0)-units)),.12,L-.12)
    dist=np.linalg.norm(units[:,None]-units[None,:],axis=2)
    compat=np.exp(-np.abs(np.tanh(e[:,None])-np.tanh(e[None,:])))
    target=np.exp(-dist/.58)*compat
    R+=dt*(.055*target*(1-R)-.025*(1-target)*R-.002*R)
    np.fill_diagonal(R,0); R=np.clip(R,0,1)
    if step%30==0: frames.append((phi.copy(),units.copy(),len(comps(R))))
groups=comps(R); sizes=sorted(map(len,groups),reverse=True)
cross=int(np.sum((R>=.16)&np.triu(np.ones((n,n)),1).astype(bool)&(lineage[:,None]!=lineage[None,:])))
result={"version":"0.8","seed":SEED,"reproduction_phase_steps":steps,"autonomous_phase_steps":steps,
"initial_units_0_7":N0,"descendants_extracted":n,"parent_units_removed":N0,
"initial_daughter_only_clusters":initial_clusters,"final_clusters":len(groups),"final_cluster_sizes":sizes,
"final_links_above_threshold":int(np.sum((R>=.16)&np.triu(np.ones((n,n)),1).astype(bool))),
"cross_lineage_links_above_threshold":cross,"mean_abs_phi_at_extraction":float(np.mean(np.abs(phi_extract))),
"mean_abs_phi_final":float(np.mean(np.abs(phi))),"max_abs_phi_final":float(np.max(np.abs(phi))),
"mean_abs_memory_at_extraction":float(np.mean(np.abs(memory_extract))),
"mean_abs_memory_final":float(np.mean(np.abs(memory))),"threshold":.16,
"note":"Solo descendientes; campo y memoria heredados del entorno; sin nueva reproducción."}
Path("genesis_dig_08_resultados.json").write_text(json.dumps(result,indent=2,ensure_ascii=False))
fig,ax=plt.subplots(figsize=(7,6)); im=ax.imshow(phi,origin="lower",extent=[0,L,0,L],cmap="coolwarm")
ax.scatter(units[:,0],units[:,1],c=[plt.cm.tab10(int(v)%10) for v in lineage],edgecolor="black",s=30)
ax.set_title("Génesis DIG 0.8 — campo final y descendientes"); fig.colorbar(im,ax=ax); fig.savefig("genesis_dig_espacio_informacional_08.png",dpi=160); plt.close(fig)
fig,ax=plt.subplots(figsize=(6,6)); lim=max(.3,max(np.max(np.abs(f[0])) for f in frames))
im=ax.imshow(frames[0][0],origin="lower",extent=[0,L,0,L],cmap="coolwarm",vmin=-lim,vmax=lim)
sc=ax.scatter(frames[0][1][:,0],frames[0][1][:,1],c="white",edgecolor="black",s=25)
def update(i):
    f=frames[i]; im.set_data(f[0]); sc.set_offsets(f[1]); ax.set_title(f"Paso autónomo {i*30} | clústeres {f[2]}")
    return im,sc
ani=FuncAnimation(fig,update,frames=len(frames),interval=65); ani.save("genesis_dig_espacio_informacional_08.gif",writer=PillowWriter(fps=16)); plt.close(fig)
print(json.dumps(result,indent=2,ensure_ascii=False))

"""
GÉNESIS DIG 0.6 — Ecosistema informacional exploratorio
Autor: José María Pérez Rodríguez (JMPR)

Modelo computacional exploratorio. No representa una ley física demostrada.
Dependencias: numpy, matplotlib.
Ejecución: python genesis_dig_espacio_informacional_06.py
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from pathlib import Path
import json

OUT = Path(".")
rng = np.random.default_rng(20261202)
L, NGRID = 10.0, 100
xg = np.linspace(0,L,NGRID); yg = np.linspace(0,L,NGRID)
X,Y = np.meshgrid(xg,yg); dx=L/(NGRID-1)
dt,steps=0.012,1800
D,gamma=0.075,0.12
memory_gain,memory_decay=0.16,0.025
source_gain,sigma=0.34,0.34
N_STRUCT=7
palette=plt.cm.tab10(np.linspace(0,1,N_STRUCT))
structures=[]
for i in range(N_STRUCT):
    center=rng.uniform(1.2,8.8,size=2)
    n=int(rng.integers(3,6))
    units=np.clip(center+rng.normal(0,0.22,size=(n,2)),0.15,L-0.15)
    q=float(rng.uniform(-0.55,0.75))
    R=rng.uniform(0.25,0.65,size=(n,n)); R=(R+R.T)/2; np.fill_diagonal(R,0)
    structures.append(dict(units=units,q=q,R=R,mobility=float(rng.uniform(0.025,0.065)),
                           response=float(rng.uniform(0.18,0.32)),emission=float(rng.uniform(0.75,1.15)),color=palette[i]))
phi=np.zeros((NGRID,NGRID)); memory=np.zeros_like(phi)
def org(R):
    n=len(R); return float(R.sum()/(n*(n-1))) if n>1 else 0.0
def source(pos,strength):
    out=np.zeros_like(phi)
    for p in pos: out += np.exp(-((X-p[0])**2+(Y-p[1])**2)/(2*sigma**2))
    return strength*out
def lap(a):
    p=np.pad(a,1,mode="edge")
    return (p[1:-1,2:]+p[1:-1,:-2]+p[2:,1:-1]+p[:-2,1:-1]-4*a)/dx**2
def sample(a,pos):
    ix=np.clip(np.rint(pos[:,0]/L*(NGRID-1)).astype(int),0,NGRID-1)
    iy=np.clip(np.rint(pos[:,1]/L*(NGRID-1)).astype(int),0,NGRID-1)
    return a[iy,ix]
def grad_sample(a,pos):
    gy,gx=np.gradient(a,dx,dx)
    ix=np.clip(np.rint(pos[:,0]/L*(NGRID-1)).astype(int),0,NGRID-1)
    iy=np.clip(np.rint(pos[:,1]/L*(NGRID-1)).astype(int),0,NGRID-1)
    return np.column_stack((gx[iy,ix],gy[iy,ix]))
snaps=[]
for step in range(steps+1):
    total=np.zeros_like(phi)
    for s in structures:
        strength=source_gain*s["emission"]*s["q"]*(0.25+0.75*org(s["R"]))
        total += source(s["units"],strength)
    memory += dt*(0.22*total-memory_decay*memory)
    phi += dt*(D*lap(phi)-gamma*phi+total+memory_gain*memory)
    memory=np.clip(memory,-3,3); phi=np.clip(phi,-4,4)
    for s in structures:
        own=source(s["units"],source_gain*s["emission"]*s["q"]*(0.25+0.75*org(s["R"])))
        ext=phi-0.03*own/max(gamma,1e-6)
        E=float(np.mean(sample(ext,s["units"])))
        r=np.tanh(E)
        s["q"]=float(np.clip(s["q"]+dt*(-0.10*s["q"]+s["response"]*r),-1.5,1.5))
        if len(s["R"])>1:
            s["R"] += dt*(0.16*max(r,0)*(1-s["R"])-0.12*max(-r,0)*s["R"]-0.012*s["R"])
            s["R"]=np.clip(s["R"],0,1); np.fill_diagonal(s["R"],0)
        s["units"] += dt*(s["mobility"]*grad_sample(phi,s["units"])+0.10*(s["units"].mean(axis=0)-s["units"]))
        s["units"]=np.clip(s["units"],0.12,L-0.12)
        drive=s["q"]*E
        if len(s["units"])<9 and drive>0.18 and rng.random()<0.018:
            idx=int(rng.integers(0,len(s["units"])))
            new=np.clip(s["units"][idx]+rng.normal(0,0.20,size=2),0.12,L-0.12)
            n=len(s["units"]); s["units"]=np.vstack((s["units"],new))
            Rn=np.zeros((n+1,n+1)); Rn[:n,:n]=s["R"]
            d=np.linalg.norm(s["units"][:n]-new,axis=1); Rn[-1,:-1]=0.18*np.exp(-d/0.55); Rn[:-1,-1]=Rn[-1,:-1]; s["R"]=Rn
        elif len(s["units"])>3 and drive< -0.18 and rng.random()<0.012:
            idx=int(rng.integers(0,len(s["units"])))
            s["units"]=np.delete(s["units"],idx,axis=0); s["R"]=np.delete(np.delete(s["R"],idx,axis=0),idx,axis=1)
    if step%30==0:
        snaps.append((phi.copy(),memory.copy(),[s["units"].copy() for s in structures],[len(s["units"]) for s in structures]))
# Figure final
fig,axs=plt.subplots(1,2,figsize=(12,5),constrained_layout=True)
a=axs[0].imshow(phi,origin="lower",extent=[0,L,0,L],cmap="coolwarm")
axs[0].set_title("Campo informacional Φ — final")
for s in structures: axs[0].scatter(s["units"][:,0],s["units"][:,1],s=28,color=s["color"],edgecolor="black",linewidth=.4)
fig.colorbar(a,ax=axs[0],shrink=.8)
b=axs[1].imshow(memory,origin="lower",extent=[0,L,0,L],cmap="PuOr")
axs[1].set_title("Memoria espacial M — final")
for s in structures: axs[1].scatter(s["units"][:,0],s["units"][:,1],s=25,color=s["color"],edgecolor="black",linewidth=.4)
fig.colorbar(b,ax=axs[1],shrink=.8)
fig.savefig(OUT/"genesis_dig_espacio_informacional_06.png",dpi=160); plt.close(fig)
# GIF
fig,ax=plt.subplots(figsize=(6.5,6))
lim=max(0.3,max(np.max(np.abs(z[0])) for z in snaps))
im=ax.imshow(snaps[0][0],origin="lower",extent=[0,L,0,L],cmap="coolwarm",vmin=-lim,vmax=lim)
sc=[ax.scatter([],[],s=34,color=palette[i],edgecolor="black",linewidth=.4) for i in range(N_STRUCT)]
ax.set(xlim=(0,L),ylim=(0,L),xlabel="x",ylabel="y")
title=ax.set_title("Génesis DIG 0.6 — paso 0")
def update(k):
    z=snaps[k]; im.set_data(z[0])
    for i in range(N_STRUCT): sc[i].set_offsets(z[2][i])
    title.set_text(f"Génesis DIG 0.6 — paso {k*30} | unidades: {z[3]}")
    return [im,*sc,title]
ani=FuncAnimation(fig,update,frames=len(snaps),interval=55,blit=False)
ani.save(OUT/"genesis_dig_espacio_informacional_06.gif",writer=PillowWriter(fps=18))
plt.close(fig)
summary={"version":"0.6","seed":20261202,"steps":steps,"grid":[NGRID,NGRID],"structures":N_STRUCT,
         "units_initial":29,"units_final":[len(s["units"]) for s in structures],
         "q_final":[s["q"] for s in structures],"organization_final":[org(s["R"]) for s in structures],
         "mean_abs_phi":float(np.mean(np.abs(phi))),"max_abs_phi":float(np.max(np.abs(phi))),
         "mean_abs_memory":float(np.mean(np.abs(memory)))}
(OUT/"genesis_dig_06_resultados.json").write_text(json.dumps(summary,indent=2),encoding="utf-8")
print(json.dumps(summary,indent=2))

"""GÉNESIS DIG 0.7 — reproducción y organizaciones emergentes.
Autor: José María Pérez Rodríguez (JMPR)
Modelo exploratorio; no representa una ley física demostrada.
Dependencias: numpy, matplotlib. Ejecutar: python genesis_dig_espacio_informacional_07.py
"""
from pathlib import Path
import json
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

OUT = Path('.')
SEED = 20261202
rng = np.random.default_rng(SEED)
L, NG = 10.0, 100
xg = np.linspace(0, L, NG); yg = np.linspace(0, L, NG)
X, Y = np.meshgrid(xg, yg); dx = L/(NG-1)
dt, steps = 0.012, 1800
D, gamma = 0.075, 0.12
memory_gain, memory_decay = 0.16, 0.025
source_gain, sigma = 0.34, 0.34
N_INITIAL_STRUCTURES = 7
MAX_UNITS = 100
palette = plt.cm.tab10(np.linspace(0, 1, 10))
units, q, emission, response, mobility, lineage = [], [], [], [], [], []
initial_group = []
initial_relations = []
for sid in range(N_INITIAL_STRUCTURES):
    center = rng.uniform(1.2, 8.8, size=2)
    n = int(rng.integers(3, 6))
    points = np.clip(center + rng.normal(0, .22, size=(n, 2)), .15, L-.15)
    q0 = float(rng.uniform(-.55, .75))
    for p in points:
        units.append(p); q.append(q0)
    # Mantener los mismos sorteos y matrices internas iniciales de la versión 0.6.
    R0 = rng.uniform(.25, .65, size=(n,n)); R0 = (R0+R0.T)/2; np.fill_diagonal(R0,0)
    initial_relations.append(R0.copy())
    mob = float(rng.uniform(.025, .065))
    resp = float(rng.uniform(.18, .32))
    emit = float(rng.uniform(.75, 1.15))
    for _ in range(n):
        emission.append(emit); response.append(resp); mobility.append(mob)
        lineage.append(sid); initial_group.append(sid)
units = np.asarray(units, dtype=float); q = np.asarray(q)
emission = np.asarray(emission); response = np.asarray(response); mobility = np.asarray(mobility)
lineage = np.asarray(lineage, dtype=int)
N0 = len(units)
R = np.zeros((MAX_UNITS, MAX_UNITS), dtype=float)
offset = 0
for block in initial_relations:
    nb = len(block)
    R[offset:offset+nb, offset:offset+nb] = block
    offset += nb
phi = np.zeros((NG, NG)); memory = np.zeros_like(phi)

def lap(a):
    p = np.pad(a, 1, mode='edge')
    return (p[1:-1,2:] + p[1:-1,:-2] + p[2:,1:-1] + p[:-2,1:-1] - 4*a)/dx**2

def sample(a, pos):
    ix = np.clip(np.rint(pos[:,0]/L*(NG-1)).astype(int), 0, NG-1)
    iy = np.clip(np.rint(pos[:,1]/L*(NG-1)).astype(int), 0, NG-1)
    return a[iy, ix]

def grad_sample(a, pos):
    gy, gx = np.gradient(a, dx, dx)
    ix = np.clip(np.rint(pos[:,0]/L*(NG-1)).astype(int), 0, NG-1)
    iy = np.clip(np.rint(pos[:,1]/L*(NG-1)).astype(int), 0, NG-1)
    return np.column_stack((gx[iy,ix], gy[iy,ix]))

def source(pos, strengths):
    out = np.zeros_like(phi)
    for p, strength in zip(pos, strengths):
        out += strength*np.exp(-((X-p[0])**2+(Y-p[1])**2)/(2*sigma**2))
    return out

def components(n, matrix, threshold=.16):
    seen = set(); groups = []
    for root in range(n):
        if root in seen: continue
        stack = [root]; seen.add(root); comp = []
        while stack:
            u = stack.pop(); comp.append(u)
            for v in np.where(matrix[u,:n] >= threshold)[0]:
                if int(v) not in seen:
                    seen.add(int(v)); stack.append(int(v))
        groups.append(comp)
    return groups

snaps = []
birth_events = 0
for step in range(steps+1):
    n = len(units)
    strengths = source_gain*emission*q*(.25+.75*np.array([
        R[i,:n].sum()/(n-1) if n > 1 else 0 for i in range(n)]))
    total = source(units, strengths)
    memory += dt*(.22*total-memory_decay*memory)
    phi += dt*(D*lap(phi)-gamma*phi+total+memory_gain*memory)
    memory = np.clip(memory, -3, 3); phi = np.clip(phi, -4, 4)
    exposure = sample(phi, units)
    q = np.clip(q + dt*(-.10*q + response*np.tanh(exposure)), -1.5, 1.5)
    units += dt*(mobility[:,None]*grad_sample(phi, units) + .06*(units.mean(axis=0)-units))
    units = np.clip(units, .12, L-.12)
    if n > 1:
        delta = units[:,None,:]-units[None,:,:]
        dist = np.sqrt(np.sum(delta*delta, axis=2))
        compat = np.exp(-np.abs(np.tanh(exposure[:,None])-np.tanh(exposure[None,:])))
        target = np.exp(-dist/.58)*compat
        dR = .055*target*(1-R[:n,:n]) - .025*(1-target)*R[:n,:n] - .002*R[:n,:n]
        R[:n,:n] += dt*dR
        np.fill_diagonal(R[:n,:n], 0)
        R[:n,:n] = np.clip(R[:n,:n], 0, 1)
    # Reproducción condicionada por la respuesta local al campo compartido.
    if n < MAX_UNITS:
        drive = q*np.tanh(exposure)
        eligible = np.where(drive > .22)[0]
        if len(eligible) and rng.random() < .045:
            parent = int(rng.choice(eligible))
            new_pos = np.clip(units[parent]+rng.normal(0,.24,size=2), .12, L-.12)
            units = np.vstack((units,new_pos))
            q = np.append(q, np.clip(q[parent]+rng.normal(0,.06),-1.5,1.5))
            emission = np.append(emission, np.clip(emission[parent]*rng.normal(1,.04),.5,1.4))
            response = np.append(response, np.clip(response[parent]*rng.normal(1,.04),.12,.4))
            mobility = np.append(mobility, np.clip(mobility[parent]*rng.normal(1,.05),.015,.08))
            lineage = np.append(lineage, lineage[parent])
            R[n,:n] = R[:n,n] = 0
            R[n,parent] = R[parent,n] = .28
            birth_events += 1
            n += 1
    if step % 30 == 0:
        comps = components(len(units), R)
        snaps.append((phi.copy(), memory.copy(), units.copy(), [len(c) for c in comps]))

final_groups = components(len(units), R)
summary = {
    'version':'0.7', 'seed':SEED, 'steps':steps, 'grid':[NG,NG],
    'initial_structures':N_INITIAL_STRUCTURES, 'initial_units':N0,
    'final_units':int(len(units)), 'birth_events':birth_events,
    'final_organizations':len(final_groups),
    'final_organization_sizes':sorted([len(c) for c in final_groups], reverse=True),
    'cross_lineage_links_above_threshold':int(np.sum((R[:len(units),:len(units)]>=.16) &
        (np.triu(np.ones((len(units),len(units))),1)>0) & (lineage[:,None]!=lineage[None,:]))),
    'mean_abs_phi':float(np.mean(np.abs(phi))), 'max_abs_phi':float(np.max(np.abs(phi))),
    'mean_abs_memory':float(np.mean(np.abs(memory))),
    'interpretation_note':'Organizaciones = componentes conexos de la red global con umbral 0.16; el umbral es una convención del modelo.'
}
fig, axs = plt.subplots(1,2,figsize=(12,5),constrained_layout=True)
im=axs[0].imshow(phi,origin='lower',extent=[0,L,0,L],cmap='coolwarm')
axs[0].scatter(units[:,0],units[:,1],s=25,c=[palette[int(x)%10] for x in lineage],edgecolor='black',linewidth=.3)
axs[0].set_title('Campo informacional Φ — 0.7'); fig.colorbar(im,ax=axs[0],shrink=.8)
im2=axs[1].imshow(memory,origin='lower',extent=[0,L,0,L],cmap='PuOr')
axs[1].scatter(units[:,0],units[:,1],s=22,c=[palette[int(x)%10] for x in lineage],edgecolor='black',linewidth=.3)
axs[1].set_title('Memoria espacial M — 0.7'); fig.colorbar(im2,ax=axs[1],shrink=.8)
fig.savefig(OUT/'genesis_dig_espacio_informacional_07.png',dpi=160); plt.close(fig)
fig, ax = plt.subplots(figsize=(6.5,6))
lim=max(.3,max(np.max(np.abs(s[0])) for s in snaps))
im=ax.imshow(snaps[0][0],origin='lower',extent=[0,L,0,L],cmap='coolwarm',vmin=-lim,vmax=lim)
sc=ax.scatter([],[],s=28,edgecolor='black',linewidth=.3)
title=ax.set_title('Génesis DIG 0.7 — paso 0')
def update(k):
    z=snaps[k]; im.set_data(z[0]); sc.set_offsets(z[2])
    sc.set_color('white')
    title.set_text(f'Génesis DIG 0.7 — paso {k*30} | organizaciones: {len(z[3])} | unidades: {len(z[2])}')
    return im,sc,title
ani=FuncAnimation(fig,update,frames=len(snaps),interval=55,blit=False)
ani.save(OUT/'genesis_dig_espacio_informacional_07.gif',writer=PillowWriter(fps=18)); plt.close(fig)
(OUT/'genesis_dig_07_resultados.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps(summary,indent=2,ensure_ascii=False))

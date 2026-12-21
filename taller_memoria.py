MEM = 32
FIJOS = [(6, 2), (21, 2)]
PROCS = [
    ("P1", 0, 5, 6), ("P2", 1, 3, 6), ("P3", 2, 5, 8),
    ("P4", 3, 1, 7), ("P5", 4, 2, 7), ("P6", 5, 2, 5),
]

def primer_ajuste(huecos, kb, ptr=0):
    return next((i for i, t in huecos if t >= kb), None)

def mejor_ajuste(huecos, kb, ptr=0):
    cands = [(t, i) for i, t in huecos if t >= kb]
    return min(cands, key=lambda x: (x[0], x[1]))[1] if cands else None

def siguiente_ajuste(huecos, kb, ptr=0):
    orden = [h for h in huecos if h[0] >= ptr] + [h for h in huecos if h[0] < ptr]
    return next((i for i, t in orden if t >= kb), None)

def get_huecos(ocup):
    ocup = sorted(ocup)
    huecos, cur = [], 0
    for ini, fin, _ in ocup:
        if ini > cur: huecos.append((cur, ini - cur))
        cur = max(cur, fin)
    return huecos + ([(cur, MEM - cur)] if cur < MEM else [])

def simular(nombre, alg):
    print(f"\n--- {nombre} ---")
    ocup = [(i, i + t, "#") for i, t in FIJOS]
    activos, cola, pend = [], [], list(PROCS)
    ptr = t = 0
    while pend or cola or activos:
        fin_ids = {pid for fin, _, _, pid in activos if fin == t}
        activos = [a for a in activos if a[0] != t]
        ocup = [o for o in ocup if o[2] not in fin_ids]
        cola += [p for p in pend if p[1] == t]
        pend = [p for p in pend if p[1] != t]
        sig_cola = []
        for pid, _, dur, kb in cola:
            ini = alg(get_huecos(ocup), kb, ptr)
            if ini is not None:
                ocup.append((ini, ini + kb, pid))
                activos.append((t + dur, ini, ini + kb, pid))
                ptr = (ini + kb) % MEM
            else:
                sig_cola.append((pid, 0, dur, kb))
        cola = sig_cola
        mapa = ["."] * MEM
        for i, f, tag in ocup:
            for k in range(i, f): mapa[k] = "#" if tag == "#" else tag[1]
        print(f"t={t:2d} | {''.join(mapa)} | cola={[p[0] for p in cola]}")
        t += 1

for nombre, fn in [("Primer", primer_ajuste), ("Mejor", mejor_ajuste), ("Siguiente", siguiente_ajuste)]:
    simular(nombre, fn)
    

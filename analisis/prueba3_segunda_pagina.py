"""Prueba 3, cotejo (no sellado): ¿lee la tabla v2, ya cerrada, la segunda página de la carta de 1571, que no se usó para hacerla?
Uso: python3 -I analisis/prueba3_segunda_pagina.py .
Misma medida que la prueba 2. Control: 1000 veces, la tabla v2 con los valores repartidos al azar entre los signos de su misma clase
(consonantes, marcas de vocal, signos de vocal, grupos y palabras)."""
import random, re, sys, unicodedata
from pathlib import Path
ROOT = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(ROOT / "analisis")); sys.dont_write_bytecode = True
import tabla_v1 as V1, tabla_v2 as V2, tabla_v3 as V3
SEED = 20410003
def plano(s):
    s = "".join(c for c in unicodedata.normalize("NFD", s.replace("ç", "z")) if unicodedata.category(c) != "Mn").lower()
    return re.sub("[^a-z]", "", s.replace("v", "u").replace("y", "i").replace("j", "i").replace("majestad", "magestad"))
def dist(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        q = [i]
        for j, y in enumerate(b, 1): q.append(min(p[j] + 1, q[-1] + 1, p[j - 1] + (x != y)))
        p = q
    return p[-1]
L = []
for l in (ROOT / "transcripcion/carta_1571-12-10_p2_v1.txt").read_text(encoding="utf-8").splitlines():
    if l[0] == "#": continue
    s, e = l[5:].split(" = "); L.append((l[:4], re.sub(r"\{.*?\}", " ", s).split(), plano(e)))
def texto(gs, val):
    o = []
    for g in gs:
        if g in V2.ANULA:
            if o: o[-1] = ""
        else: o.append(val(g) or "")
    return plano("".join(o))
def total(val):
    p = [(texto(g, val), e) for _, g, e in L]
    return 1 - sum(dist(a, e) for a, e in p) / sum(max(len(a), len(e)) for a, e in p)
def barajada(r):
    def b(d, ks):
        v = [d[k] for k in ks]; r.shuffle(v); return {**d, **dict(zip(ks, v))}
    num = b(V1.NUM, sorted(V1.NUM)); voc = b(V1.VOC, [",", "*", ".", "'", ";"]); voc["_"] = voc[";"]
    una = {**V1.SOLO, **{k: v for k, v in V2.EPOCA.items() if len(v) == 1}}; una = b(una, sorted(una))
    dos = {k: v for k, v in V2.EPOCA.items() if len(v) == 2}; dos = b(dos, sorted(dos))
    pal = {k: v for k, v in {**V2.EPOCA, **V2.ENERO}.items() if len(v) > 2}; pal = b(pal, sorted(pal))
    base = b(V2.BASE, sorted(V2.BASE)); ent = {**una, **dos, **pal}
    def val(g):
        g = g.rstrip("?")
        if g in ent: return ent[g]
        v = V1.valor(g, num=num, voc=voc, solo={})
        if v is not None: return v
        m = re.fullmatch(r"(oT|zp|Eb|[SLfEXnG])([.*,';_])", g)
        return base[m[1]] + voc[m[2]] if m else None
    return val
r = random.Random(SEED); neg = [total(barajada(r)) for _ in range(1000)]
t = [g for _, gs, _ in L for g in gs]; sin = sorted({g for g in t if V2.valor(g) is None and g not in V2.ANULA})
x = total(V2.valor)
out = [f"signos: {len(t)}; sin valor en la tabla v2: {sum(g in sin for g in t)} ({', '.join(sin)})",
       f"parecido con el texto de la época, tabla v1 (cerrada antes de ver esta carta): {total(V1.valor):.3f}",
       f"parecido, tabla v2 (cerrada antes de copiar esta página): {x:.3f}",
       f"v2 barajada: media {sum(neg)/1000:.3f}, máximo {max(neg):.3f}; p = {(1 + sum(v >= x for v in neg)) / 1001:.4f}",
       f"parecido, tabla v3 (usa ese mismo texto; no es prueba): {total(V3.valor):.3f}", ""]
for n, g, e in L: out += [n, "   v2      " + " ".join(V2.leer(g)), "   época   " + e]
s = "\n".join(out) + "\n"; (ROOT / "resultados/prueba3_segunda_pagina.txt").write_text(s, encoding="utf-8"); print(s)

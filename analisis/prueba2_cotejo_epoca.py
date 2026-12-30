"""Prueba 2, cotejo (no ciego): ¿coincide la tabla cerrada con el descifrado que se escribió en 1571 sobre la carta anterior de Doria?
Uso: python3 -I analisis/prueba2_cotejo_epoca.py .
Parecido = 1 - distancia de edición / longitud mayor. Los signos sin valor no aportan letras. Control: 1000 tablas v1 barajadas igual que en la prueba 1."""
import random, re, sys, unicodedata
from pathlib import Path
ROOT = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(ROOT / "analisis")); sys.dont_write_bytecode = True
import tabla_v1 as V1, tabla_v2 as V2
SEED = 20410002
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
par = lambda a, b: 1 - dist(a, b) / max(len(a), len(b), 1)
L = []
for l in (ROOT / "transcripcion/carta_1571-12-10_v1.txt").read_text(encoding="utf-8").splitlines():
    if l[0] == "#": continue
    s, e = l[5:].split(" = "); L.append((l[:4], re.sub(r"\{.*?\}", " ", s).split(), plano(e)))
def lee1(gs, **k): return plano("".join(V1.valor(g, **k) or "" for g in gs))
def total(f): return 1 - sum(dist(f(g), e) for _, g, e in L) / sum(max(len(f(g)), len(e)) for _, g, e in L)
def barajada(r):
    def b(d, ks):
        v = [d[k] for k in ks]; r.shuffle(v); return {**d, **dict(zip(ks, v))}
    voc = b(V1.VOC, [",", "*", ".", "'", ";"]); voc["_"] = voc[";"]
    return dict(num=b(V1.NUM, sorted(V1.NUM)), voc=voc, solo=b(V1.SOLO, sorted(V1.SOLO)))
r = random.Random(SEED); neg = []
for _ in range(1000):
    k = barajada(r); neg.append(total(lambda g: lee1(g, **k)))
f2 = lambda g: plano("".join(V2.leer(g)))
t = [g for _, gs, _ in L for g in gs]; con = sum(V1.valor(g) is not None for g in t)
out = [f"signos: {len(t)}; con valor en la tabla v1: {con} ({con/len(t):.0%}); con valor en la v2: {sum(V2.valor(g) is not None or g in V2.ANULA for g in t)}",
       f"parecido con el texto de la época, tabla v1 (cerrada antes): {total(lee1):.3f}", f"barajadas: media {sum(neg)/1000:.3f}, máximo {max(neg):.3f}",
       f"parecido, tabla v2 (usa ese mismo texto; no es prueba): {total(f2):.3f}", ""]
for n, g, e in L: out += [f"{n} v1 {par(lee1(g), e):.2f}  v2 {par(f2(g), e):.2f}", "   signos  " + " ".join(V2.leer(g)), "   época   " + e]
s = "\n".join(out) + "\n"; (ROOT / "resultados/prueba2_cotejo_epoca.txt").write_text(s, encoding="utf-8"); print(s)

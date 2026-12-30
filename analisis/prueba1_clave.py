"""Prueba 1 (Doria, 1572): ¿la tabla v1, sacada de tres renglones, da castellano en los renglones que no se usaron?

Uso:  python3 -I analisis/prueba1_clave.py . calibrar | comprobar

Reserva: renglones 1.01, 1.03-1.07, 1.11-1.13 y 2.01 (no se han leído con la tabla). Fuera: 1.00, 1.02, 1.08, 1.09 y 1.10.
Medida: castellano por letra (logaritmo medio de cada letra según las tres anteriores; modelo de letras del Quijote, 1.ª parte).
Los signos sin valor, las palabras en claro y «87» cortan el texto.
Control negativo: 1000 tablas barajadas (las 13 consonantes, repartidas al azar entre los números; las vocales, entre las marcas; las de las letras, igual).
Control positivo: 1000 veces, trozos del Quijote (2.ª parte) con las mismas longitudes y un 5 % de letras cambiadas.
"""
import json, math, random, re, sys, unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve(); FASE = sys.argv[2]
sys.path.insert(0, str(ROOT / "analisis")); sys.dont_write_bytecode = True
import tabla_v1 as T

SEED, N, RES, PRE = 20410001, 1000, ROOT / "resultados", "prueba1_clave"
RESERVA = ["1.01", "1.03", "1.04", "1.05", "1.06", "1.07", "1.11", "1.12", "1.13", "2.01"]
ABC = "abcdefghilmnñopqrstuxz"


def plano(s):
    s = unicodedata.normalize("NFD", s.replace("ç", "z")).replace("n\u0303", "ñ").replace("N\u0303", "ñ")
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").lower()
    s = s.replace("v", "u").replace("y", "i").replace("j", "i").replace("k", "c").replace("w", "u")
    return "".join(c for c in s if c in ABC)


TXT = (ROOT / "datos/referencia/pg2000_es_quijote.txt").read_text(encoding="utf-8")
i0, i1 = TXT.find("En un lugar de la Mancha"), TXT.rfind("Segunda parte del ingenioso caballero"); assert 0 < i0 < i1
MOD, OTRA = plano(TXT[i0:i1]), plano(TXT[i1:i1 + 900000])
N4, N3 = Counter(MOD[i:i + 4] for i in range(len(MOD) - 3)), Counter(MOD[i:i + 3] for i in range(len(MOD) - 2))
N2, N1 = Counter(MOD[i:i + 2] for i in range(len(MOD) - 1)), Counter(MOD)


def lp(c, x):
    p = (N1[x] + 1) / (len(MOD) + len(ABC))
    if c: p = (N2[c[-1:] + x] + 20 * p) / (N1[c[-1:]] + 20)
    if len(c) > 1: p = (N3[c[-2:] + x] + 20 * p) / (N2[c[-2:]] + 20)
    if len(c) > 2: p = (N4[c[-3:] + x] + 20 * p) / (N3[c[-3:]] + 20)
    return math.log(p)


def nota(tr):
    s = [lp(t[max(0, i - 3):i], x) for t in tr for i, x in enumerate(t)]
    return sum(s) / max(1, len(s))


def leer(**k):
    o = []
    for l in (ROOT / "transcripcion/copia_v1.txt").read_text(encoding="utf-8").splitlines():
        if l[:4] not in RESERVA: continue
        cur = ""
        for g in re.sub(r"\{.*?\}", "|", l[5:]).split():
            v = None if g in ("|", "87") else T.valor(g, **k)
            if v is None: o.append(cur); cur = ""
            else: cur += v
        o.append(cur)
    return [plano(t) for t in o if plano(t)]


def barajada(r):
    def b(d, ks):
        v = [d[k] for k in ks]; r.shuffle(v); return {**d, **dict(zip(ks, v))}
    voc = b(T.VOC, [",", "*", ".", "'", ";"]); voc["_"] = voc[";"]
    return dict(num=b(T.NUM, sorted(T.NUM)), voc=voc, solo=b(T.SOLO, sorted(T.SOLO)))


r = random.Random(SEED)
neg = sorted(nota(leer(**barajada(r))) for _ in range(N))
largos = [len(t) for t in leer(**barajada(random.Random(1)))]
pos = []
for _ in range(N):
    tr = []
    for n in largos:
        a = r.randrange(len(OTRA) - n); tr.append("".join(r.choice(ABC) if r.random() < .05 else c for c in OTRA[a:a + n]))
    pos.append(nota(tr))
pos.sort(); q = lambda v, p: v[int(p * (N - 1))]
umbral = max(neg[-1], (sum(neg) / N + sum(pos) / N) / 2)
info = dict(prueba=1, semilla=SEED, reserva=RESERVA, letras_aprox=sum(largos), trozos=len(largos), negativo=dict(media=round(sum(neg) / N, 3), p95=round(q(neg, .95), 3), maximo=round(neg[-1], 3)),
            positivo=dict(p05=round(q(pos, .05), 3), media=round(sum(pos) / N, 3)), umbral=round(umbral, 3),
            prediccion="La nota de la tabla v1 en la reserva supera el umbral (el mayor entre la mejor barajada y el punto medio de los dos controles).",
            la_refuta="Una nota igual o menor que el umbral.")
if FASE == "calibrar":
    (RES / f"{PRE}_prediccion.json").write_text(json.dumps(info, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (RES / f"{PRE}_al_registrar.py.txt").write_text(Path(__file__).read_text(encoding="utf-8") + "\n# ---- tabla_v1.py ----\n" + (ROOT / "analisis/tabla_v1.py").read_text(encoding="utf-8"), encoding="utf-8")
    print(json.dumps(info, ensure_ascii=False, indent=1))
else:
    x = nota(leer()); p = (1 + sum(v >= x for v in neg)) / (N + 1)
    t = f"nota de la tabla v1 en la reserva: {x:.3f}\numbral: {umbral:.3f}\nbarajadas: media {sum(neg)/N:.3f}, máximo {neg[-1]:.3f}; p = {p:.4f}\ncontrol positivo: media {sum(pos)/N:.3f}, p05 {q(pos,.05):.3f}\nresultado: {'SÍ' if x > umbral else 'NO'}\n\ntrozos leídos:\n" + "\n".join(leer()) + "\n"
    (RES / f"{PRE}_resultado.txt").write_text(t, encoding="utf-8"); print(t)

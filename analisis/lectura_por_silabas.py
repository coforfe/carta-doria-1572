"""Lectura de la carta del 3-1-1572 por sílabas, con la tabla v3, y recuento de dónde sale cada valor.
Uso: python3 -I analisis/lectura_por_silabas.py ."""
import re, sys
from pathlib import Path
ROOT = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(ROOT / "analisis")); sys.dont_write_bytecode = True
import tabla_v1 as V1, tabla_v2 as V2, tabla_v3 as V3
SENTIDO = re.compile(r"64|M\+|q[.*,';_]?")
out, n = [], dict(total=0, anulados=0, v1=0, epoca=0, sentido=0, dudosos=0)
for l in (ROOT / "transcripcion/copia_v3.txt").read_text(encoding="utf-8").splitlines():
    if l[0] == "#": continue
    fila = []
    for tr in re.split(r"(\{.*?\})", l[5:]):
        if tr.startswith("{"): fila.append(tr); continue
        gs = tr.split(); fila += V3.leer(gs)
        for i, g in enumerate(gs):
            n["total"] += 1; b = g.rstrip("?")
            if g in V3.ANULA or (i + 1 < len(gs) and gs[i + 1] in V3.ANULA): n["anulados"] += 1
            elif b in V2.DUDOSO: n["dudosos"] += 1
            elif V1.valor(g) is not None: n["v1"] += 1
            elif SENTIDO.fullmatch(b): n["sentido"] += 1
            else: assert V3.valor(g) is not None, g; n["epoca"] += 1
    out.append(l[:4] + " " + " ".join(fila))
u = n["total"] - n["anulados"]
out += ["", f"signos: {n['total']}; anulados y sus avisos: {n['anulados']}; con texto: {u}"]
for k, t in (("v1", "tabla v1, cerrada antes de la prueba 1"), ("epoca", "los da además el descifrado de 1571"), ("sentido", "solo por el sentido (64, M+, q)"), ("dudosos", "dudosos (75, E', S.)")):
    out.append(f"  {n[k]:3d} ({n[k]/u:.1%}) {t}")
s = "\n".join(out) + "\n"; (ROOT / "resultados/lectura_v3_por_silabas.txt").write_text(s, encoding="utf-8"); print(s)

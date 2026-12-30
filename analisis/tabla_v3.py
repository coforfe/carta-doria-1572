"""Tabla v3, de edición (30-12-2026): la v2 más los cuatro signos que solo salen en la segunda página de la carta del 10-12-1571.
Los da el descifrado de la época. El 5 es además el que pide la regla alfabética: b, justo antes de 6 c."""
import re
import tabla_v1 as V1, tabla_v2 as V2

PAGINA2 = {"39": "embaxador", "50": "hombre"}
BASE = {"5": "b", "r": "pr"}
ANULA = V2.ANULA


def valor(g):
    g = g.rstrip("?")
    if g in PAGINA2: return PAGINA2[g]
    m = re.fullmatch(r"([5r])([.*,';_])", g)
    return BASE[m[1]] + V1.VOC[m[2]] if m else V2.valor(g)


def leer(grupos):
    o = []
    for g in grupos:
        if g in ANULA:
            if o: o[-1] = "·"
        else:
            v = valor(g); o.append(f"<{g}>" if v is None else v)
    return o

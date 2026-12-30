"""Tabla v2, de edición (30-12-2026). La v1, sellada y comprobada, no se toca. Aquí van los signos que la v1 dejaba sin valor.
ENERO: sale del sentido de la carta del 3-1-1572. EPOCA: además lo da el descifrado de la época de la carta del 10-12-1571 (EST,LEG,1401,106)."""
import re
import tabla_v1 as V1

EPOCA = {"Q": "e", "o-": "e", "-o": "e", "V": "o", "up": "o", "X": "y", "P": "ll", "M_": "ss", "Mp": "rr", "zp": "i", "z+": "i", "87": "vuestra magestad",
         "42": "franceses", "41": "francia", "83": "tierra"}
BASE = {"S": "tr", "L": "ch", "oT": "x", "f": "br", "E": "z", "X": "y", "zp": "i", "n": "fr", "Eb": "bl", "G": "gr"}   # con marca de vocal; las da el texto de la época
ENERO = {"M+": "ff", "64": "officio", "q": "pl"}       # solo por el sentido
DUDOSO = {"75": "¿rey de Francia?", "E'": "ño?", "S.": "vi?"}
ANULA = {"N.", ".N."}                                    # borra el signo anterior


def valor(g):
    g = g.rstrip("?")
    for d in (DUDOSO, EPOCA, ENERO):
        if g in d: return d[g]
    v = V1.valor(g)
    if v is not None: return v
    m = re.fullmatch(r"(oT|zp|Eb|[SLfEXnGq])([.*,';_])", g)
    return None if not m else (BASE.get(m[1]) or ENERO[m[1]]) + V1.VOC[m[2]]


def leer(grupos):
    o = []
    for g in grupos:
        if g in ANULA:
            if o: o[-1] = "·"
        else:
            v = valor(g); o.append(f"<{g}>" if v is None else v)
    return o

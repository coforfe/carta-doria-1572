"""Tabla v1 (30-12-2026), cerrada antes de la prueba 1. No se corrige: los cambios van en una tabla nueva.

De dónde sale: de los renglones 1.09 y 1.10, del final del 1.08 y del trozo igual del 1.02 («muchos … sin hazer ninguna … ocasion»), y de una regla:
los números van en orden alfabético de consonantes (qu en su sitio) y las marcas dan la vocal. Sin marca, el número es la consonante sola.
  «muchos 7. h 17 B 15. sin hazer ninguna 12* 13 6. …»: muchos di-a-s a-quí sin hazer ninguna me-n-ció-n
  «7* 11' 15* 14' 7. h 18' 6, 16 T 11 17* 16 np. 6. n+ 7* 87»: de lo que po-di-a to-ca-r a-l se-r-vi-ci-o de V. Mg.
  «14' 16 13' 7, 16 ocasion»: po-r no da-r ocasión
Lo no visto en esos renglones (8 f, 9 g, 10 h, y las marcas de abajo ; y _ = u) sale solo de la regla. Los demás signos no tienen valor (None)."""
import re

NUM = {"6": "c", "7": "d", "8": "f", "9": "g", "10": "h", "11": "l", "12": "m", "13": "n", "14": "p", "15": "qu", "16": "r", "17": "s", "18": "t"}
VOC = {",": "a", "*": "e", ".": "i", "'": "o", ";": "u", "_": "u", "": ""}
SOLO = {"T": "a", "h": "a", "B": "a", "n+": "o"}
ENTERO = {"87": "vuestra majestad"}


def valor(g, num=NUM, voc=VOC, solo=SOLO):
    g = g.rstrip("?")
    if g in ENTERO:
        return ENTERO[g]
    if g in solo:
        return solo[g]
    m = re.fullmatch(r"(\d+|np)([.*,';_]?)", g)
    if not m or (m[1] not in num and m[1] != "np"):
        return None
    c = "v" if m[1] == "np" else num[m[1]]
    return ("q" if c == "qu" and not m[2] else c) + voc[m[2]]

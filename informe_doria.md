# Informe: la carta en cifra de Juan Andrea Doria a Felipe II (Génova, 3 de enero de 1572)

Archivo General de Simancas, EST,LEG,1402,259; [PARES 4638894](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/4638894).
Estudio histórico, lingüístico y paleográfico. «Cifra», «clave» y «descifrar» se refieren solo a estos textos. Escrito el 2026-12-30.

## La idea general

Doria escribe unas palabras en claro y otras en cifra, en la misma frase. Con tres renglones donde las palabras en claro dan el tema se sacó una tabla:
los números son consonantes en orden alfabético y la marca da la vocal. Esa tabla se cerró y se probó en los otros diez renglones. Daba castellano.
Después encontramos otra carta de Doria, de tres semanas antes, con la misma cifra y el descifrado de la época encima. Coincide.

## Qué es de quién

- **La clave**, sacada aquí de la propia carta. No la hemos encontrado publicada ni coincide con las 131 tablas de Cyphersolver que tenemos copiadas (2026-12-30).
- **La lectura**, nuestra. No hemos encontrado ninguna anterior publicada, pero el dorso dice «descifrada»: en 1572 ya la leyeron.
- **El texto de la carta de diciembre de 1571**, de quien la descifró entonces. Nos da o confirma los signos que la primera tabla no tenía.
- **Orden de los hechos**, visible en el historial: copia de los signos → tabla v1 → predicción sellada → resultado → carta de 1571 y tabla v2 →
  segunda página de esa carta y tabla v3.

## La copia de los signos

- Un solo lector, un modelo de Claude, en el visor de PARES. Reglas: [`protocolo_transcripcion_v1.md`](analisis/protocolo_transcripcion_v1.md).
- La copia v1 se hizo sin ninguna clave y no se ha tocado. La v2 cambia dos signos, vistos otra vez a cinco aumentos, y lo dice en su cabecera.
  La v3 quita una duda, la del 11 de «los» (1.03), vista hasta catorce aumentos tras la revisión de Cyphersolver (aviso 5458). Quien miró ya conocía la lectura.
- 295 signos. Seis son tres errores y sus tres avisos de anulación; quedan 289 con texto.

## Pruebas

### Prueba 1 · ¿Da castellano la tabla en los renglones que no se usaron? (2026-12-30)

- **Script:** `analisis/prueba1_clave.py` · **Semilla:** 20410001 · **Predicción sellada:** sí, commit `5754525`.
- **Resultados:** `resultados/prueba1_clave_*`.

**Antes de mirar.** La tabla v1 sale de los renglones 1.09 y 1.10, del final del 1.08 y de un trozo igual del 1.02. Se reservan los otros diez con cifra
seguida. La medida es la nota media por letra en un modelo de letras del *Quijote*. Se predijo que superaría −3,135, la mejor de mil tablas barajadas.
La refutaría una nota igual o menor.

**Resultado.** Se cumple: −2,026. Las barajadas dan −3,962 de media. Castellano de verdad con un 5 % de letras cambiadas da −2,485. p = 0,001.

**Límite.** Mide si el texto parece castellano, no si cada sílaba está bien. Los trozos cortados por signos sin valor no cuentan.

### Prueba 2 · ¿Coincide con el descifrado de 1571? Primera página (2026-12-30)

- **Script:** `analisis/prueba2_cotejo_epoca.py` · **Semilla:** 20410002 · **Predicción sellada:** no.
- **Resultados:** `resultados/prueba2_cotejo_epoca.txt`.

**Antes de mirar.** La tabla v1 estaba cerrada antes de ver esta carta. Se compara lo que da con el texto escrito encima en 1571.

**Resultado.** Parecido de 0,784 (1 es idéntico); la mejor de mil barajadas, 0,502. Con la tabla v2, 0,960, pero la v2 usa ese mismo texto.

**Límite.** No es ciega: quien copió los signos conocía la tabla y veía el descifrado.

### Prueba 3 · ¿Y la segunda página, que no se usó para la tabla v2? (2026-12-30)

- **Script:** `analisis/prueba3_segunda_pagina.py` · **Semilla:** 20410003 · **Predicción sellada:** no.
- **Resultados:** `resultados/prueba3_segunda_pagina.txt`.

**Antes de mirar.** La tabla v2 se guardó en el commit `5053c44`, antes de copiar esta página. Se compara igual que en la prueba 2.

**Resultado.** Parecido de 0,882; la mejor de mil barajadas, 0,480. Fallan casi solo los signos que no habían salido nunca: 39 embaxador, 50 hombre,
«r» (pr) y el 5. El 5 vale «b», la letra que pide la regla alfabética justo antes del 6, «c».

**Límite.** El descifrado ya se había leído al ver la carta por primera vez, y quien copia lo conocía.

## De dónde sale cada signo

| Origen | Signos | Parte |
|:---|:---:|:---:|
| Tabla v1, cerrada antes de la prueba 1 | 235 | 81,3 % |
| Los da además el descifrado de 1571 | 47 | 16,3 % |
| Solo por el sentido (64, ff, pl) | 4 | 1,4 % |
| Dudosos (75, ño, vi) | 3 | 1,0 % |

Recuento: `analisis/lectura_por_silabas.py`, `resultados/lectura_v3_por_silabas.txt`.

**Por palabras:** la revisión de Cyphersolver contó 110 de 116 sin duda (94,8 %). Con «los» aclarada son 111 (95,7 %). Los cinco huecos son «Señoría», «servimos», «demostrándole», «platicar» (la q sale una vez) y el 75.

## Comprobaciones de fuera

- **Julio Centurión existió y estaba allí.** La tabla leyó su nombre antes de que lo buscáramos. La ficha de una carta del embajador Padilla del 14 de
  diciembre de 1571 habla de «la llegada de Julio Centurión, capitán de la gente de armas de Francia»
  ([PARES 3550981](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3550981)).
- **La madre de Doria era una Centurión**, Ginetta ([Wikipedia](https://it.wikipedia.org/wiki/Adamo_Centurione)). La carta de 1571 llama a Julio «primo hermano de mi madre».
- **Lo echaron.** La ficha de una carta de Padilla del 14 de agosto de 1572 menciona su expulsión
  ([PARES 3661219](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3661219)). Solo hemos visto la ficha.

## Lo que no se sabe

- Quién es el 75.
- Dónde está el descifrado de 1572. Buscado en PARES por palabras de la ficha, sin agotar.
- Si el Rey contestó: hay una minuta del 26 de enero de 1572 ([PARES 3661770](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3661770)), pero el visor daba error.

# Carta en cifra de Juan Andrea Doria a Felipe II, Génova, 1572: un estudio reproducible

[English](README.md) · **Español**

**Parte de la serie [Cartas en clave](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md).**

> **Estado:**
> - **La carta se lee entera**, salvo a quién nombra el número 75. [Aquí está la lectura](lectura_carta_1572_doria.md).
> - **La clave ha salido de la propia carta.** Se cerró, se probó con la predicción sellada y después coincidió con un descifrado de 1571 de otra
>   carta de Doria.
> - No hemos encontrado ninguna lectura anterior publicada, pero el dorso dice «descifrada»: en 1572 ya la leyeron, y no hemos encontrado ese texto
>   ([límites](#límites)).
> - Aviso en Cyphersolver: [5458](https://github.com/dbourdeau/cyphersolver/issues/5458). **Falta** que lo revise una persona experta.

**Ir a:** [Contexto y personajes](#contexto-histórico-y-personajes) · [Qué dice](#qué-dice-en-español-y-en-inglés) · [La clave y el sistema](#la-clave-y-el-sistema-de-cifrado) · [Pruebas](#todas-las-pruebas-en-orden) · [Límites](#límites) · [Reproducirlo](#cómo-reproducirlo)

## Resumen ejecutivo

*Última actualización: 30 de diciembre de 2026.*

El 3 de enero de 1572, tres meses después de Lepanto, el almirante genovés **Juan Andrea Doria** escribió a Felipe II. Un pariente suyo, **Julio
Centurión**, había llegado a Génova de parte de Francia. Doria y el embajador español trabajaban para que la República lo echara. Lo hacían con
cuidado: que pareciera asunto de los genoveses y que nadie nombrara al rey de España.

La carta está en el Archivo General de Simancas (EST,LEG,1402,259) y se ve en [PARES](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/4638894).
Mezcla en la misma frase palabras en claro y palabras en cifra: 295 signos en quince renglones.

Este es un estudio histórico y lingüístico. «Cifra», «clave» y «descifrar» se refieren solo a estos textos del siglo XVI.

### Lo que sabemos

- **La clave funciona donde no se usó para hacerla** (comprobado): salió de tres renglones y un trozo, y en los diez que se reservaron da castellano, mucho mejor
  que mil claves barajadas (prueba 1).
- **Coincide con un descifrado de la época** (comprobado): otra carta de Doria, del 10 de diciembre de 1571, usa la misma cifra y lleva el texto
  escrito encima (pruebas 2 y 3).
- **Los números van en orden alfabético**: 5 b, 6 c, 7 d… 18 t; y los de palabras: 39 embaxador, 41 Francia… 87 Vuestra Majestad.
- **El secretario podía borrar**: el signo «N» anula el que tiene delante.
- **La historia coincide con otras fuentes**: las fichas de PARES hablan de la [llegada](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3550981)
  de Julio Centurión, «capitán de la gente de armas de Francia», y de su [expulsión](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3661219).

### Lo que no sabemos

- **Quién es el 75.** Creemos que el rey de Francia (inferido).
- **Dónde está el descifrado de 1572.**
- **Qué respondió el Rey.** Hay una [minuta del 26 de enero](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3661770), pero el visor daba error.

## Contexto histórico y personajes

**Por qué se escribió.** Génova era una república independiente, aliada de España: Doria mismo servía a Felipe II con sus galeras. En diciembre de 1571 Centurión llegó con un ofrecimiento para Doria, que se lo contó al Rey: «de franceses se puede fiar poco o nada».

**Qué preocupaba.** Que Centurión siguiera «platicando» en la ciudad. Y que, si se notaba la mano de España, Francia pudiera quejarse. Por eso Doria
actúa como «ciudadano» de Génova.

**Qué pasó después.** La ficha de una carta del embajador, del 14 de agosto de 1572, menciona la
[expulsión de Julio Centurión](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3661219). Solo hemos visto la ficha.

**Quién es quién**

- *Escribe:* **[Juan Andrea Doria](https://es.wikipedia.org/wiki/Giovanni_Andrea_Doria)** (1539-1606), almirante genovés al servicio de Felipe II. Mandó un
  ala de la flota en [Lepanto](https://es.wikipedia.org/wiki/Batalla_de_Lepanto).
- *Recibe:* **[Felipe II](https://es.wikipedia.org/wiki/Felipe_II_de_Espa%C3%B1a)**.
- *Se menciona a:* **Sancho de Padilla**, embajador de España en Génova; y **Julio Centurión**, «primo hermano» de la madre de Doria, que era
  [Ginetta Centurione](https://it.wikipedia.org/wiki/Adamo_Centurione).

## Qué dice, en español y en inglés

La parte que lleva cifra, entera. En **negrita**, lo cifrado. Ortografía y puntuación regularizadas; «[ ]» es nuestro.
Texto completo, con la ortografía de la carta: [español](lectura_carta_1572_doria.md) · [inglés](lectura_carta_1572_doria.en.md).

| Español | Inglés |
|:---|:---|
| «Habiendo parecido al embajador don Sancho de Padilla y a mí **que no convenía al servicio de Vuestra Majestad, ni a la quietud deste lugar, que se entretuviese** muchos **días aquí Julio Centurión,**» | «It having seemed to the Ambassador, Don Sancho de Padilla, and to me **that it did not suit Your Majesty's service, nor the quiet of this place, that Julio Centurión should linger here** many **days,**» |
| «**hanse ido haciendo los oficios que han parecido** para **mover a la Señoría (?) a echarle fuera**, aprovechándome **en esto del nombre de ciudadano, y tratándolo con mucho recato** y como **negocio suyo dellos,**» | «**the steps that seemed fitting have been taken** to **move the Signoria (?) to put him out**, I making use **in this of my standing as a citizen, and handling it with great caution** and as **their own affair,**» |
| «**y demostrándole lo que** podía **importar el darle lugar de platicar** muchos **días aquí**, sin hacer ninguna **mención de lo que podía tocar al servicio de Vuestra Majestad,**» | «**and showing them what** it could **matter to give him room to carry on his dealings here** for many **days**, without making any **mention of what might touch Your Majesty's service,**» |
| «**por no dar** ocasión **al [75: ¿rey de Francia?] de quejarse de que los que servimos (?) a Vuestra Majestad hagamos mal oficio en sus cosas y contra los que le sirven a él;**» | «**so as not to give** occasion **to the [75: King of France?] to complain that we who serve (?) Your Majesty do ill offices in his affairs and against those who serve him;**» |
| «**y el negocio está ya en término que tengo esperanza que habrá el efecto que se desea.**» | «**and the business is now at a point where I have hope that it will have the effect that is desired.**» |

<!-- clave -->
## La clave y el sistema de cifrado

**De quién es.** La hemos sacado aquí, de la propia carta. No la hemos encontrado publicada, ni coincide con ninguna de las 131 tablas de
[Cyphersolver](https://github.com/dbourdeau/cyphersolver) que hemos comparado.

**Cómo salió.** Doria deja palabras en claro entre la cifra, y esas palabras dan el tema: «sin hazer ninguna … de lo que … a Vuestra Majestad … ocasión».
En esos renglones se vio que los números eran consonantes en orden alfabético y que la marca daba la vocal. Con esa regla se cerró la tabla.

![Cinco signos de la carta: 12 con trazo debajo, mu; L con trazo encima, cho; 16 con punto encima, re; 6 con punto debajo, ca; 18 con trazo encima, to](docs/img/silabas.svg)

*«Mucho recato», renglón 1.06 de la [copia](transcripcion/copia_v3.txt). Dibujo propio: las formas son esquemáticas.*

**Los números son la consonante**

| Número | Vale | Número | Vale | Número | Vale |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 5 | b (1) | 10 | h | 15 | qu |
| 6 | c, ç | 11 | l | 16 | r |
| 7 | d | 12 | m | 17 | s |
| 8 | f | 13 | n | 18 | t |
| 9 | g | 14 | p | n con rabo de p | v |

**La marca da la vocal.** Sin marca, la consonante va sola.

| Marca | Vocal |
|:---:|:---:|
| punto debajo | a |
| punto encima | e |
| punto detrás | i |
| trazo encima | o |
| trazo debajo | u |

**Vocales sueltas**

| Vocal | Signos |
|:---:|:---:|
| a | T · B · b con doble tachado |
| e | ϙ · o con un trazo a la derecha · o con un trazo a la izquierda |
| i | z con rabo · z con cruz |
| o | V · u con cruz · u con rabo |
| y | ξ (también con marca: ya, yo) |

**Grupos de consonantes** (llevan la misma marca de vocal, salvo los dobles)

| Signo | Vale | Signo | Vale | Signo | Vale |
|:---:|:---:|:---:|:---:|:---:|:---:|
| S | tr | є con travesaño | z | r | pr (1) |
| L | ch | f | br | P | ll |
| o con una T encima | x | n | fr (1) | M con rabo | rr (1) |
| ε redonda | bl (1) | q | pl (2) | M con raya debajo | ss |
| 8 con rabo | gr (1) | | | M con cruz | ff (2) |

**Palabras enteras**

| Número | Vale | Número | Vale | Número | Vale |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 39 | embaxador (1) | 50 | hombre (1) | 75 | ¿rey de Francia? |
| 41 | Francia (1) | 64 | officio (2) | 83 | tierra (1) |
| 42 | franceses (1) | | | 87 | Vuestra Majestad |

**Una N entre puntos** anula el signo anterior.

*(1): solo sale en la carta de diciembre de 1571, y lo da su descifrado de la época. (2): solo por el sentido. El 70 sale dos veces en la carta de 1571
y las dos está anulado: no sabemos qué vale.*

**Cuánta seguridad hay.** De los 289 signos con texto, 235 (81 %) se leen con la tabla cerrada antes de la prueba; 47 (16 %) los da además el descifrado
de 1571; 4 (1 %), solo el sentido; y 3 (1 %) son dudosos: el 75, el «ño» de «Señoría» y el «vi» de «servimos».
Está [contado signo a signo](resultados/lectura_v3_por_silabas.txt).
<!-- /clave -->

## Cambios recientes y conclusiones

### Una duda menos en la copia: «los» · 30 de diciembre de 2026

- Dan Bourdeau pidió en Cyphersolver ([aviso 5458](https://github.com/dbourdeau/cyphersolver/issues/5458)) mirar otra vez cuatro sitios. En «los» la raya sobre el 11 es clara: la duda se quita, en una copia nueva.
- Los otros tres siguen igual: «demostrándole», dudosa; «Señoría» y «servimos», con un signo que no da lo que pide el sentido.
- Contadas palabras enteras, 111 de las 116 en cifra salen sin duda (95,7 %). Las otras dos que faltan son «platicar» y el 75. La lectura no cambia.

### La carta se lee con una clave sacada de ella misma · 30 de diciembre de 2026

- La clave se cerró con tres renglones y un trozo, y funcionó en los diez que se reservaron.
- Leyó el nombre de Julio Centurión antes de que supiéramos que el archivo hablaba de él.
- Una carta anterior de Doria, con su descifrado de la época, lo confirma y completa la tabla.

## Todas las pruebas, en orden

| Prueba | Pregunta | Resultado | Medida |
|:---:|:---|:---:|:---:|
| 1 | ¿Da castellano la clave en los diez renglones reservados? (sellada) | Sí | −2,03; castellano de verdad, −2,49; la mejor de mil claves barajadas, −3,14; p = 0,001 |
| 2 | ¿Coincide con el descifrado de 1571, primera página? | Sí | parecido del 78 %; la mejor barajada, 50 % |
| 3 | ¿Y en la segunda página, no usada para la tabla v2? | Sí | parecido del 88 %; la mejor barajada, 48 % |

La medida de la prueba 1 es la nota media por letra en un modelo del *Quijote*: cuanto más cerca de cero, más castellano. En las otras dos, 100 % es el
mismo texto letra por letra. Detalle, predicción sellada y límites en [`informe_doria.md`](informe_doria.md).

## Límites

- **Ya se descifró en 1572.** Lo dice el dorso. Hemos buscado ese texto en PARES por las palabras de la ficha, sin agotar la búsqueda. Si aparece, servirá
  para comprobar esta lectura.
- **Puede estar impresa o citada** en algún libro que no hemos visto. NO VERIFICADO.
- **Un solo lector**, un modelo de Claude, copió los signos. No hay segunda copia independiente.
- **Las pruebas 2 y 3 no están selladas ni son ciegas:** quien copiaba conocía la clave y el descifrado. La tabla, eso sí, estaba cerrada antes.
- **Las fotos no están aquí.** Se han mirado en el visor de PARES, sin descargarlas.

## Cómo reproducirlo

Los programas solo leen la transcripción de estas dos cartas. La prueba 1 necesita además el texto del *Quijote* (Proyecto Gutenberg, libro 2000, en
`datos/referencia/pg2000_es_quijote.txt`). Ver [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/prueba1_clave.py . comprobar
python3 -I analisis/prueba2_cotejo_epoca.py .
python3 -I analisis/prueba3_segunda_pagina.py .
python3 -I analisis/lectura_por_silabas.py .
```

## Licencia y créditos

- **Documentos e imágenes:** Ministerio de Cultura, Archivo General de Simancas, EST,LEG,1402,259 y EST,LEG,1401,106, PARES. Documentos en dominio público.
- **La carta está en el catálogo** de [Cyphersolver](https://github.com/dbourdeau/cyphersolver), proyecto de Dan Bourdeau (entrada 745).
- **Este trabajo:** código con licencia MIT ([LICENSE](LICENSE)); textos, figuras y resultados, con CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- Transcripción, clave y lectura hechas con Claude Code (Claude, de Anthropic), dirigido por el autor.

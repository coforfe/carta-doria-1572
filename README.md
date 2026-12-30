# Juan Andrea Doria to Philip II in cipher, Genoa, 1572: a reproducible study

**English** · [Español](README.es.md)

**Part of the series [Letters in cipher](https://github.com/coforfe/cartas-cifradas).**

> **Status:**
> - **The letter is read in full**, except for whom the number 75 names. [Here is the reading](lectura_carta_1572_doria.en.md).
> - **The key came out of the letter itself.** It was closed, tested with the prediction sealed, and then matched a decipherment of 1571 of another
>   letter by Doria.
> - We have found no earlier published reading, but the back says «descifrada» (deciphered): it was read in 1572, and we have not found that text
>   ([limits](#limits)).
> - Notice on Cyphersolver: [5458](https://github.com/dbourdeau/cyphersolver/issues/5458). **Still needed:** review by an expert.

**Go to:** [Context and people](#historical-context-and-people) · [What it says](#what-it-says-in-spanish-and-english) · [The key and the system](#the-key-and-the-cipher-system) · [Tests](#all-tests-in-order) · [Limits](#limits) · [Reproduce it](#how-to-reproduce-it)

## Executive summary

*Last updated: 30 December 2026.*

On 3 January 1572, three months after Lepanto, the Genoese admiral **Juan Andrea Doria** (Giovanni Andrea Doria) wrote to Philip II. A kinsman of his,
**Julio Centurión** (Giulio Centurione), had arrived in Genoa on behalf of France. Doria and the Spanish ambassador were working to have the Republic
put him out. They went about it with care: it was to look like the Genoese's own affair, and nobody was to mention the King of Spain.

The letter is in the Archivo General de Simancas (EST,LEG,1402,259) and can be seen on [PARES](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/4638894).
It mixes ordinary words and words in cipher within the same sentence: 295 signs on fifteen lines.

This is a historical and linguistic study. «Cipher», «key» and «decipher» refer only to these sixteenth-century texts.

### What we know

- **The key works where it was not used to build it** (checked): it came from three lines and a fragment, and on the ten lines set aside it gives
  Spanish, far better than a thousand shuffled keys (test 1).
- **It matches a decipherment of the time** (checked): another letter by Doria, of 10 December 1571, uses the same cipher and has the text written
  above it (tests 2 and 3).
- **The numbers run in alphabetical order**: 5 b, 6 c, 7 d… 18 t; and so do those for words, in Spanish: 39 embaxador, 41 Francia… 87 Vuestra Majestad.
- **The secretary could erase**: the sign «N» cancels the one before it.
- **The story matches other sources**: the PARES records speak of the [arrival](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3550981)
  of Julio Centurión, «capitán de la gente de armas de Francia» (captain of the French men-at-arms), and of his
  [expulsion](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3661219).

### What we do not know

- **Who 75 is.** We think the King of France (inferred).
- **Where the decipherment of 1572 is.**
- **What the King replied.** There is a [draft of 26 January](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3661770), but the viewer gave an error.

## Historical context and people

**Why it was written.** Genoa was an independent republic allied with Spain: Doria himself served Philip II with his galleys. In December 1571 Centurión
arrived with an offer for Doria, who told the King about it: «of Frenchmen one can trust little or nothing».

**What was worrying them.** That Centurión should go on with his dealings in the city. And that, if Spain's hand were noticed, France might complain.
That is why Doria acts as a «citizen» of Genoa.

**What happened next.** The record of a letter by the ambassador, of 14 August 1572, mentions the
[expulsion of Julio Centurión](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3661219). We have seen only the record.

**Who is who**

- *Writes:* **[Juan Andrea Doria](https://en.wikipedia.org/wiki/Giovanni_Andrea_Doria)** (1539-1606), Genoese admiral in the service of Philip II. He commanded a
  wing of the fleet at [Lepanto](https://en.wikipedia.org/wiki/Battle_of_Lepanto).
- *Receives:* **[Philip II](https://en.wikipedia.org/wiki/Philip_II_of_Spain)**.
- *Mentioned:* **Sancho de Padilla**, Spanish ambassador in Genoa; and **Julio Centurión**, «first cousin» of Doria's mother, who was
  [Ginetta Centurione](https://it.wikipedia.org/wiki/Adamo_Centurione).

## What it says, in Spanish and English

The part that contains cipher, in full. In **bold**, what was in cipher. Spelling and punctuation regularised; «[ ]» is ours.
Full text, with the spelling of the letter: [Spanish](lectura_carta_1572_doria.md) · [English](lectura_carta_1572_doria.en.md).

| Spanish | English |
|:---|:---|
| «Habiendo parecido al embajador don Sancho de Padilla y a mí **que no convenía al servicio de Vuestra Majestad, ni a la quietud deste lugar, que se entretuviese** muchos **días aquí Julio Centurión,**» | «It having seemed to the Ambassador, Don Sancho de Padilla, and to me **that it did not suit Your Majesty's service, nor the quiet of this place, that Julio Centurión should linger here** many **days,**» |
| «**hanse ido haciendo los oficios que han parecido** para **mover a la Señoría (?) a echarle fuera**, aprovechándome **en esto del nombre de ciudadano, y tratándolo con mucho recato** y como **negocio suyo dellos,**» | «**the steps that seemed fitting have been taken** to **move the Signoria (?) to put him out**, I making use **in this of my standing as a citizen, and handling it with great caution** and as **their own affair,**» |
| «**y demostrándole lo que** podía **importar el darle lugar de platicar** muchos **días aquí**, sin hacer ninguna **mención de lo que podía tocar al servicio de Vuestra Majestad,**» | «**and showing them what** it could **matter to give him room to carry on his dealings here** for many **days**, without making any **mention of what might touch Your Majesty's service,**» |
| «**por no dar** ocasión **al [75: ¿rey de Francia?] de quejarse de que los que servimos (?) a Vuestra Majestad hagamos mal oficio en sus cosas y contra los que le sirven a él;**» | «**so as not to give** occasion **to the [75: King of France?] to complain that we who serve (?) Your Majesty do ill offices in his affairs and against those who serve him;**» |
| «**y el negocio está ya en término que tengo esperanza que habrá el efecto que se desea.**» | «**and the business is now at a point where I have hope that it will have the effect that is desired.**» |

<!-- clave -->
## The key and the cipher system

**Whose it is.** We drew it here, from the letter itself. We have not found it published, nor does it match any of the 131 tables of
[Cyphersolver](https://github.com/dbourdeau/cyphersolver) that we compared.

**How it came out.** Doria leaves ordinary words among the cipher, and those words give the subject: «sin hazer ninguna … de lo que … a Vuestra
Majestad … ocasión» (without making any … of what … to Your Majesty … occasion). On those lines it could be seen that the numbers were consonants in
alphabetical order and that the mark gave the vowel. With that rule the table was closed.

![Five signs from the letter: 12 with a stroke below, mu; L with a stroke above, cho; 16 with a dot above, re; 6 with a dot below, ca; 18 with a stroke above, to](docs/img/syllables.svg)

*«Mucho recato» (great caution), line 1.06 of the [copy](transcripcion/copia_v3.txt). Our own drawing: the shapes are schematic.*

**The numbers are the consonant**

| Number | Value | Number | Value | Number | Value |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 5 | b (1) | 10 | h | 15 | qu |
| 6 | c, ç | 11 | l | 16 | r |
| 7 | d | 12 | m | 17 | s |
| 8 | f | 13 | n | 18 | t |
| 9 | g | 14 | p | n with the tail of a p | v |

**The mark gives the vowel.** With no mark, the consonant stands alone.

| Mark | Vowel |
|:---:|:---:|
| dot below | a |
| dot above | e |
| dot after | i |
| stroke above | o |
| stroke below | u |

**Vowels on their own**

| Vowel | Signs |
|:---:|:---:|
| a | T · B · b crossed twice |
| e | ϙ · o with a stroke on the right · o with a stroke on the left |
| i | z with a tail · z with a cross |
| o | V · u with a cross · u with a tail |
| y | ξ (also with a mark: ya, yo) |

**Groups of consonants** (they take the same vowel marks, except the doubles)

| Sign | Value | Sign | Value | Sign | Value |
|:---:|:---:|:---:|:---:|:---:|:---:|
| S | tr | є with a crossbar | z | r | pr (1) |
| L | ch | f | br | P | ll |
| o with a T above | x | n | fr (1) | M with a tail | rr (1) |
| round ε | bl (1) | q | pl (2) | M with a line below | ss |
| 8 with a tail | gr (1) | | | M with a cross | ff (2) |

**Whole words**

| Number | Value | Number | Value | Number | Value |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 39 | embaxador (1) | 50 | hombre (1) | 75 | rey de Francia? |
| 41 | Francia (1) | 64 | officio (2) | 83 | tierra (1) |
| 42 | franceses (1) | | | 87 | Vuestra Majestad |

**An N between dots** cancels the sign before it.

*(1): it occurs only in the letter of December 1571, and its decipherment of the time gives it. (2): from the sense alone. The number 70 occurs twice in
the letter of 1571 and both times it is cancelled: we do not know its value.*

**How certain it is.** Of the 289 signs that carry text, 235 (81 %) are read with the table closed before the test; 47 (16 %) are given as well by the
decipherment of 1571; 4 (1 %), by the sense alone; and 3 (1 %) are doubtful: the 75, the «ño» of «Señoría» and the «vi» of «servimos».
It is [counted sign by sign](resultados/lectura_v3_por_silabas.txt).
<!-- /clave -->

## Recent changes and conclusions

### One doubt fewer in the copy: «los» · 30 December 2026

- On Cyphersolver ([notice 5458](https://github.com/dbourdeau/cyphersolver/issues/5458)) Dan Bourdeau asked us to look at four places again. In «los» the stroke above the 11 is clear: the doubt goes, in a new copy.
- The other three stay as they were: «demostrándole», doubtful; «Señoría» and «servimos», with a sign that does not give what the sense requires.
- Counted in whole words, 111 of the 116 in cipher come out with no doubt (95.7 %). The other two missing are «platicar» and the 75. The reading does not change.

### The letter is read with a key drawn from itself · 30 December 2026

- The key was closed with three lines and a fragment, and it worked on the ten lines set aside.
- It read the name of Julio Centurión before we knew that the archive spoke of him.
- An earlier letter by Doria, with its decipherment of the time, confirms the table and completes it.

## All tests, in order

| Test | Question | Result | Measure |
|:---:|:---|:---:|:---:|
| 1 | Does the key give Spanish on the ten lines set aside? (sealed) | Yes | −2.03; genuine Spanish, −2.49; the best of a thousand shuffled keys, −3.14; p = 0.001 |
| 2 | Does it match the decipherment of 1571, first page? | Yes | 78 % alike; the best shuffled key, 50 % |
| 3 | And on the second page, not used for table v2? | Yes | 88 % alike; the best shuffled key, 48 % |

The measure of test 1 is the mean score per letter in a model of *Don Quixote*: the closer to zero, the more like Spanish. In the other two, 100 % is the
same text letter for letter. Details, sealed prediction and limits in [`informe_doria.md`](informe_doria.md) (in Spanish).

## Limits

- **It was already deciphered in 1572.** The back says so. We have looked for that text on PARES by the words of the records, not exhaustively. If it
  turns up, it will serve to check this reading.
- **It may be printed or quoted** in some book that we have not seen. NOT VERIFIED.
- **A single reader**, a Claude model, copied the signs. There is no second independent copy.
- **Tests 2 and 3 are neither sealed nor blind:** the one copying knew the key and the decipherment. The table, though, was closed beforehand.
- **The photographs are not here.** They were looked at in the PARES viewer, without downloading them.

## How to reproduce it

The programs only read the transcription of these two letters. Test 1 also needs the text of *Don Quixote* (Project Gutenberg, book 2000, at
`datos/referencia/pg2000_es_quijote.txt`). See [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/prueba1_clave.py . comprobar
python3 -I analisis/prueba2_cotejo_epoca.py .
python3 -I analisis/prueba3_segunda_pagina.py .
python3 -I analisis/lectura_por_silabas.py .
```

## Licence and credits

- **Documents and images:** Ministerio de Cultura, Archivo General de Simancas, EST,LEG,1402,259 and EST,LEG,1401,106, PARES. Documents in the public domain.
- **The letter is in the catalogue** of [Cyphersolver](https://github.com/dbourdeau/cyphersolver), a project by Dan Bourdeau (entry 745).
- **This work:** code under the MIT licence ([LICENSE](LICENSE)); text, figures and results under CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- Transcription, key and reading made with Claude Code (Claude, by Anthropic), directed by the author.

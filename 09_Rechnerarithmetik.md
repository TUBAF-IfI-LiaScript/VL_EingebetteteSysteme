<!--

author:   Sebastian Zug & André Dietrich & Fabian Bär & Claude Code (Opus 5.5)
email:    sebastian.zug@informatik.tu-freiberg.de & andre.dietrich@informatik.tu-freiberg.de & fabian.baer@student.tu-freiberg.de
version:  0.1.6
language: de
narrator: Deutsch Female

import:   https://raw.githubusercontent.com/LiaTemplates/DigiSim/master/README.md
          https://raw.githubusercontent.com/liaTemplates/AVR8js/main/README.md
          https://raw.githubusercontent.com/TUBAF-IfI-LiaScript/VL_EingebetteteSysteme/master/config.md

mark: <span style="background-color: @0;
                                  display: flex;
                                  width: calc(100% + 32px);
                                  margin: -16px;
                                  padding: 6px 16px 6px 16px;
                                  ">@1</span>
red:  @mark(#FF888888,@0)
blue: @mark(lightblue,@0)
gray: @mark(gray,@0)

-->

[![LiaScript](https://raw.githubusercontent.com/LiaScript/LiaScript/master/badges/course.svg)](https://liascript.github.io/course/?https://raw.githubusercontent.com/TUBAF-IfI-LiaScript/VL_EingebetteteSysteme/master/09_Rechnerarithmetik.md#1)

# Rechnerarithmetik

| Parameter                | Kursinformationen                                                                                        |
| ------------------------ | -------------------------------------------------------------------------------------------------------- |
| **Veranstaltung:**       | @config.lecture                                                                                          |
| **Semester:**            | @config.semester                                                                                         |
| **Hochschule:**          | `Technische Universität Freiberg`                                                                        |
| **Inhalte:**             | `Zahlendarstellung, Zweierkomplement, Carry und Overflow, Addierwerke`                                   |
| **Link auf GitHub:**     | https://github.com/TUBAF-IfI-LiaScript/VL_EingebetteteSysteme/blob/master/09_Rechnerarithmetik.md      |
| **Autoren:**             | @author                                                                                                  |

![](https://media.giphy.com/media/10PNyg7YOcaBQA/giphy-downsized.gif)

---------------------------------------------------------------------

**Lernziele:** Nach dieser Vorlesung können Sie

+ Zahlen zwischen Dual-, Oktal-, Dezimal- und Hexadezimalsystem umrechnen – auch mit Nachkommastellen – und begründen, warum $0{,}1$ im Rechner nicht exakt gespeichert wird,
+ negative Zahlen im Zweierkomplement darstellen und erklären, warum Rechner diese Darstellung verwenden,
+ bei einer Addition den Übertrag $C$ und den Überlauf $V$ bestimmen und entscheiden, welches der beiden Signale für Zahlen ohne und welches für Zahlen mit Vorzeichen gilt,
+ Halb- und Volladdierer aus ihrer Wahrheitstafel aufstellen und daraus ein Addier-/Subtrahierwerk aufbauen,
+ Ripple-Carry- und Carry-Look-Ahead-Addierer hinsichtlich Laufzeit und Schaltungsaufwand vergleichen,
+ erklären, wie der ATmega328P zwei 16-Bit-Zahlen mit `add` und `adc` addiert und warum `float`-Rechnungen auf ihm langsam sind.

<!-- kurslandkarte:knopf-start -->

<a href="https://tubaf-ifi-liascript.github.io/VL_EingebetteteSysteme/kurslandkarte/#termin=9" style="display: inline-block; padding: 0.5em 1.1em; background-color: #00718A; color: #ffffff; text-decoration: none; font-family: 'IBM Plex Sans', 'Segoe UI', system-ui, sans-serif; font-weight: 600;">🗺️ Diese Vorlesung in der Kurslandkarte →</a>

<!-- kurslandkarte:knopf-ende -->

--------------------------------------------------------------------

<!--
style="width: 80%; min-width: 420px; max-width: 720px;"
-->
```ascii

                Abstraktionsebenen

           +----------------------------+ -.
  Ebene 6  | Problemorientierte Sprache |  |
           +----------------------------+  |
                                           ⎬ Anwendungssoftware
           +----------------------------+  |
  Ebene 5  | Assemblersprache           |  |
           +----------------------------+ -.

           +----------------------------+
  Ebene 4  | Betriebssystem             |     Systemsoftware (fehlt beim ATmega328P)
           +----------------------------+

           +----------------------------+
  Ebene 3  | Instruktionsset            |     Maschinensprache
           +----------------------------+

           +----------------------------+  -.
  Ebene 2  | Mikroarchitektur           |   |
           +----------------------------+   |
                                            ⎬ Automaten, Speicher, Logik
           +----------------------------+   |       ╔═══════════════╗
  Ebene 1  | Digitale Logik             |   |    ◀══║ HIER SIND WIR!║
           +----------------------------+  -.       ╚═══════════════╝

           +----------------------------+
  Ebene 0  | E-Technik, Physik          |     Analoge Phänomene
           +----------------------------+                                      .
```

---------------------------------------------------------------------

## Aufwärmen

    --{{0}}--
In der letzten Vorlesung haben wir einen Zähler aus einem Register und einem Addierer gebaut. Ersetzt man die Konstante 0001 am Addierer durch 1111, zählt der Zähler rückwärts. Daran knüpfen wir an.

Ein 4-Bit-Register steht auf $5 = 0101_2$. Ein 4-Bit-Addierer addiert $1111_2 = 15$, das Ergebnis wird wieder ins Register geschrieben. Ein fünftes Bit gibt es nicht.

**Welcher Wert steht danach im Register (dezimal)?**

[[4]]
***************************************************************

$5 + 15 = 20 = 10100_2$. Das Register hat nur vier Bit, die führende 1 fällt weg: $0100_2 = 4$. Mit vier Bit rechnet der Addierer **modulo 16**, und $+15$ wirkt wie $-1$.

***************************************************************

**Welches 4-Bit-Muster müssen Sie addieren, damit vom Registerinhalt 3 abgezogen wird?**

[[1101]]
***************************************************************

$x + 13 = x + 16 - 3 \equiv x - 3 \pmod{16}$, und $13 = 1101_2$. Eine Subtraktion lässt sich also als Addition ausführen, wenn man die negative Zahl geschickt darstellt. Diese Darstellung heißt **Zweierkomplement**. Heute klären wir, wie man sie bildet und was der Addierer im Kasten „+1“ innen enthält.

***************************************************************

## Zahlendarstellung

    --{{0}}--
Zahlensysteme kennen Sie zum großen Teil aus der Einführung in die Informatik. Wir wiederholen nur, was wir für die Rechenwerke brauchen: Stellenwerte, Umrechnung und die Grenzen fester Bitbreiten.

            {{0-1}}
********************************************************************************

**Frühe Zahlensysteme**

Die römischen Zahlen sind eine additive Zahlschrift: Die Zeichen werden addiert, für einige Zahlen wie IV oder IX auch subtrahiert. Es gibt kein Stellenwertsystem und kein Zeichen für die Null. Mit solchen Zahlen lässt sich schlecht schriftlich rechnen.

|    |1        | 2   | 3   | 4   | 5   | 6   | 7   | 8   | 9   | 10  | 11  | 12  | 50  | 100 | 500 | 1000 | 5000 | 10.000 | 50.000 | 100.000 |
| -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- | ---- | ------ | ------ | ------- | --- |
| Majuskel | Ⅰ   | Ⅱ   | Ⅲ   | Ⅳ   | Ⅴ   | Ⅵ   | Ⅶ   | Ⅷ   | Ⅸ   | Ⅹ   | Ⅺ   | Ⅻ   | Ⅼ   | Ⅽ   | Ⅾ    | Ⅿ    | ↁ      | ↂ      | ↇ       | ↈ   |
| Minuskel | ⅰ   | ⅱ   | ⅲ   | ⅳ   | ⅴ   | ⅵ   | ⅶ   | ⅷ   | ⅸ   | ⅹ   | ⅺ   | ⅻ   | ⅼ   | ⅽ   | ⅾ    | ⅿ    |        |        |         |     |

![Eingang des Kolosseums mit der römischen Zahl LII](./images/09_Arithmetik/Colosseum-Entrance_LII.jpg "Eingang des Kolosseums mit der römischen Zahl LII (52) [^1]")

[^1]: WarpFlyght, Eingang des Kolosseums mit der römischen Zahl LII (52), https://commons.wikimedia.org/wiki/File:Colosseum-Entrance_LII.jpg

********************************************************************************

    --{{1}}--
Im Dezimalsystem hängt der Wert einer Ziffer von ihrer Stelle ab: Einer, Zehner, Hunderter. Das Binärsystem funktioniert genauso, nur mit der Basis zwei und den Ziffern null und eins. Jede Stelle ist doppelt so viel wert wie die rechts daneben.

          {{1-2}}
********************************************************************************

**Dezimale Zahlen**

Positive ganze Zahlen werden in einem Stellenwertsystem mit 10 Ziffern $x_i \in \{0,1,2,3,4,5,6,7,8,9\}$ dargestellt. Der Wert einer Ziffer hängt von ihrer Position ab:

$$
\begin{aligned}
x &= (x_{n-1} x_{n-2} \dots x_{1}x_{0})_{10} \\
x &= x_{n-1} \cdot 10^{n-1} + x_{n-2} \cdot 10^{n-2} + \dots + x_{1} \cdot 10^{1} + x_{0} \cdot 10^{0}\\
\end{aligned}
$$

Beispiel: $259_{10}=2 \cdot 10^2 + 5 \cdot 10^1 + 9 \cdot 10^0 = 200 + 50 + 9$

**Binäre Zahlen**

$$
\begin{aligned}
y &= (y_{n-1} y_{n-2} \dots y_{1} y_{0})_{2} \\
y &= y_{n-1} \cdot 2^{n-1} + y_{n-2} \cdot 2^{n-2} + \dots + y_{1} \cdot 2^{1} + y_{0} \cdot 2^{0}\\
\end{aligned}
$$

Beispiel: $11101_{2}=1 \cdot 2^4 + 1 \cdot 2^3 + 1 \cdot 2^2 + 0 \cdot 2^1 +1 \cdot 2^0 = 16 + 8 + 4 +1 = 29$

********************************************************************************

    --{{2}}--
Beides sind Sonderfälle eines Stellenwertsystems mit beliebiger Basis. Für den Rechner sind die Basen interessant, die Zweierpotenzen sind: zwei, acht und sechzehn. Achten Sie in der Tabelle unten darauf, wie viele Stellen dieselbe Zahl in jedem System braucht.

          {{2-3}}
********************************************************************************

**Verallgemeinerung: Zahlensysteme zur Basis $b$**

Jede natürliche Zahl $z$ mit $0 \leq z \leq b^n-1$ ist eindeutig als $n$-stellige Zahl zur Basis $b$ darstellbar:

$$
\begin{aligned}
z &= (z_{n-1} z_{n-2} \dots z_{1} z_{0})_{b} \\
z &= z_{n-1} \cdot b^{n-1} + z_{n-2} \cdot b^{n-2} + \dots + z_{1} \cdot b^{1} + z_{0} \cdot b^{0}\\
\end{aligned}
$$

Typische Werte für die Basis $b$:

<!-- data-type="none" -->
| Zahlensystem      | $b$        | Ziffern                                       |
| ----------------- | ---------- | --------------------------------------------- |
| Dualzahlen        | 2 ($2^1$)  | $x_i \in \{0, 1\}$                            |
| Oktalzahlen       | 8  ($2^3$) | $x_i \in \{0,1,2,3,4,5,6,7\}$                 |
| Dezimalzahlen     | 10         | $x_i \in \{0,1,2,3,4,5,6,7,8,9\}$             |
| Hexadezimalzahlen | 16 ($2^4$) | $x_i \in \{0,1,2,3,4,5,6,7,8,9,A,B,C,D,E,F\}$ |

Beispiel: $FE01_{16}=15 \cdot 16^3 + 14 \cdot 16^2 + 0 \cdot 16^1 + 1 \cdot 16^0 = 65025$

> **Aufgabe:** Informieren Sie sich über das _Sexagesimalsystem_ der babylonischen Mathematik! Warum verwendete man die 60 als Grundlage, und wo begegnet es Ihnen heute noch?

Je kleiner die Basis, desto weniger Ziffern braucht man und desto mehr Stellen. Für den Rechner ist das ein guter Tausch: Zwei Ziffern lassen sich mit zwei Spannungspegeln darstellen, die Stellen kosten nur weitere Leitungen. Beispiel $214_{10}$:

<!-- data-type="none" -->
| Zahlensystem | $x_{7}$ | $x_{6}$ | $x_{5}$ | $x_{4}$ | $x_{3}$ | $x_{2}$ | $x_{1}$ | $x_{0}$ |
| ------------ | ------- | ------- | ------- | ------- | ------- | ------- | ------- | ------- |
| Dual         | 1       | 1       | 0       | 1       | 0       | 1       | 1       | 0       |
| Oktal        |         |         |         |         |         | 3       | 2       | 6       |
| Dezimal      |         |         |         |         |         | 2       | 1       | 4       |
| Hexadezimal  |         |         |         |         |         |         | D       | 6       |

********************************************************************************

    --{{3}}--
Wie kommt man von einer Dezimalzahl zu einer anderen Basis? Man teilt immer wieder ganzzahlig durch die Basis und notiert die Reste. Von unten nach oben gelesen ergeben sie die gesuchte Zahl. Für Dualzahlen geht es mit den Zweierpotenzen oft schneller.

          {{3-4}}
********************************************************************************

**Umrechnung einer Dezimalzahl in die Basis $b$**

```
i = 0
wiederhole, bis z = 0:
  teile z ganzzahlig durch b, neues z ist der Quotient
  notiere den Rest als r[i]
  i = i + 1
lies die Reste rückwärts: x = r[i-1] ... r[1] r[0]
```

Beispiel: $29_{10}$ in eine Dualzahl

<!--
style="width: 80%; min-width: 420px; max-width: 720px;"
-->
```ascii
Der Teiler bestimmt das Zielsystem
       |
       v
  29 / 2 = 14    Rest   1   ^
  14 / 2 =  7    Rest   0   |
   7 / 2 =  3    Rest   1   | Leserichtung für die Dualzahl
   3 / 2 =  1    Rest   1   |
   1 / 2 =  0    Rest   1   |                                                  .

```
$29_{10}$ = $11101_{2}$

Für Dualzahlen geht es mit den Zweierpotenzen oft schneller: Man schreibt die Zweierpotenzen bis zur Zahl auf und zieht von links nach rechts jede Potenz ab, die noch hineinpasst (1), sonst schreibt man 0.

__Beispiel:__ $242_{10}$

<!-- data-type="none" -->
| 128         | 64        | 32       | 16      | 8     | 4     | 2     | 1   |
| ----------- | --------- | -------- | ------- | ----- | ----- | ----- | --- |
| 1           | 1         | 1        | 1       | 0     | 0     | 1     | 0   |
| $242-128=114$ | $114-64=50$ | $50-32=18$ | $18-16=2$| $2<8$ | $2<4$ | $2-2=0$ | $0<1$  |

**Wandeln Sie $523_{10}$ in eine Dualzahl um.**

[[1000001011]]
***************************************************************

<!--
style="width: 80%; min-width: 420px; max-width: 720px;"
-->
```ascii
  523 / 2 = 261   Rest   1   ^
  261 / 2 = 130   Rest   1   |
  130 / 2 =  65   Rest   0   |
   65 / 2 =  32   Rest   1   |
   32 / 2 =  16   Rest   0   |
   16 / 2 =   8   Rest   0   |                                            .
    8 / 2 =   4   Rest   0   |
    4 / 2 =   2   Rest   0   |
    2 / 2 =   1   Rest   0   |
    1 / 2 =   0   Rest   1   |
```

Mit Zweierpotenzen: $523 = 512 + 8 + 2 + 1$, also $1000001011_2$.

***************************************************************

********************************************************************************

### Gebrochene Zahlen

    --{{0}}--
Nachkommastellen funktionieren wie Vorkommastellen, nur mit negativen Exponenten. Interessant wird es bei Zahlen, die im Dezimalsystem harmlos aussehen.

Die Römer nutzten für Brüche die Basis 12, weil sich die häufigsten Brüche – eine Hälfte, ein Drittel, ein Viertel – als Vielfache von $1/12$ darstellen lassen. Der römische Name für ein Zwölftel ist _uncia_, daraus wurde das Gewichtsmaß _Unze_.

Eine Zahl mit $n$ Vor- und $m$ Nachkommastellen zur Basis $b$ hat den Wert

$$
\begin{aligned}
z &= (z_{n-1} \dots z_{1} z_{0}, z_{-1} \dots z_{-m})_b\\
z &= z_{n-1}\cdot b^{n-1} + \dots + z_{0} \cdot b^{0} + z_{-1} \cdot b^{-1} + \dots + z_{-m} \cdot b^{-m}\\
\end{aligned}
$$

<!-- data-type="none" -->
| $2^7$ | $2^6$ | $2^5$ | $2^4$ | $2^3$ | $2^2$ | $2^1$ | $2^0$ | $2^{-1}$ | $2^{-2}$ | $2^{-3}$ | $2^{-4}$ |
| ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | -------- | -------- | -------- | -------- |
| 128      |  64     |   32    | 16      |  8     |  4     |    2   | 1     | 0,5      | 0,25     | 0,125    | 0,0625   |

Beispiel: $1011{,}1101_2 = 8 + 2 + 1 + 0{,}5 + 0{,}25 + 0{,}0625 = 11{,}8125$

Für die Nachkommastellen multipliziert man wiederholt mit der Basis; der ganzzahlige Teil ist die nächste Ziffer:

```
i = 1
wiederhole, bis z = 0 (oder genug Stellen):
  z = 2 · z
  wenn z ≥ 1:  notiere 1 als r[-i], z = z - 1
  sonst:       notiere 0 als r[-i]
  i = i + 1
```

Beispiel 1: $0{,}28125_{10}$ in eine Dualzahl

<!--
style="width: 80%; min-width: 420px; max-width: 720px;"
-->
```ascii
Der Faktor bestimmt das Zielsystem
          |
          v
0,28125 · 2 = 0,5625  <  1  -> 0 |  weiter mit 0,5625
0,5625  · 2 = 1,125   >= 1  -> 1 |  weiter mit 0,125
0,125   · 2 = 0,25    <  1  -> 0 |  weiter mit 0,25
0,25    · 2 = 0,5     <  1  -> 0 |  weiter mit 0,5
0,5     · 2 = 1,0     >= 1  -> 1 v  fertig, Rest 0                          .

```

Ergebnis: $0{,}28125_{10} = 0{,}01001_2 = 0{,}25 + 0{,}03125$

**Wandeln Sie $0{,}625_{10}$ in eine Dualzahl um.**

[[0,101]]
<script>
  let s = "@input".trim().replace(".", ",");
  s === "0,101" || s === ",101"
</script>
***************************************************************

$0{,}625 \cdot 2 = 1{,}25 \to 1$, $0{,}25 \cdot 2 = 0{,}5 \to 0$, $0{,}5 \cdot 2 = 1{,}0 \to 1$. Also $0{,}101_2 = 0{,}5 + 0{,}125$.

***************************************************************

Beispiel 2: Wandeln Sie $0{,}1_{10}$ in eine Dualzahl um.

    --{{1}}--
Jetzt ein Bruch, der im Dezimalsystem ganz harmlos aussieht: null Komma eins. Wir multiplizieren wieder mit zwei und sehen, dass sich die Folge der Ziffern wiederholt. Was das für ein Programm bedeutet, zeigt der Sketch darunter.

                           {{1}}
********************************************************************************
<!--
style="width: 80%; min-width: 420px; max-width: 720px;"
-->
```ascii
  0,1 · 2 = 0,2  -> 0
  0,2 · 2 = 0,4  -> 0
  0,4 · 2 = 0,8  -> 0
  0,8 · 2 = 1,6  -> 1
  0,6 · 2 = 1,2  -> 1
  0,2 · 2 = 0,4  -> 0    ab hier wiederholt sich alles
  0,4 · 2 = 0,8  -> 0
  0,8 · 2 = 1,6  -> 1
  0,6 · 2 = 1,2  -> 1                                                       .
```

$0{,}1_{10} = 0{,}0\overline{0011}_2$ ist ein periodischer Dualbruch. Mit endlich vielen Bits speichert der Rechner nur eine Näherung. Der Sketch addiert $0{,}1$ tausendmal:

```cpp       nullkommaeins.ino
void setup() {
  Serial.begin(9600);
  float x = 0.1;
  float summe = 0;
  for (int i = 0; i < 1000; i++) {
    summe = summe + x;
  }
  Serial.println(summe, 5);
  if (summe == 100.0) {
    Serial.println("genau 100");
  } else {
    Serial.println("nicht genau 100");
  }
}

void loop() {}
```
@AVR8js.sketch

> **Merke:** Viele Dezimalbrüche wie $0{,}1$ haben keine endliche Dualdarstellung. Vergleichen Sie Kommazahlen im Programm deshalb nie mit `==`, sondern prüfen Sie, ob der Abstand klein genug ist.

********************************************************************************

### Gleitkommazahlen

    --{{0}}--
Bisher stand das Komma an einer festen Stelle. Für sehr große und sehr kleine Werte verschiebt man es und merkt sich, wohin. Das ist die Idee der Gleitkommazahl, die Sie als float kennen.

Eine Gleitkommazahl speichert eine Zahl wie in der wissenschaftlichen Schreibweise $-6{,}5 = -1{,}625 \cdot 2^2$: ein Vorzeichen, eine Mantisse und einen Exponenten. Der Standard IEEE 754 legt für 32 Bit (`float`) fest:

<!-- data-type="none" -->
| Bit         | 31          | 30 … 23                   | 22 … 0                          |
| ----------- | ----------- | ------------------------- | ------------------------------- |
| Bedeutung   | Vorzeichen $s$ | Exponent $e$ (8 Bit)   | Mantisse $m$ (23 Bit)           |
| $-6{,}5$    | 1           | $10000001_2 = 129$        | $1010000…0$                     |

$$
z = (-1)^s \cdot 1{,}m \cdot 2^{\,e-127}
$$

+ Die führende 1 vor dem Komma wird nicht gespeichert, sie ist bei jeder normalisierten Zahl da.
+ Der Exponent wird mit einem Versatz von 127 gespeichert: $e = 129$ bedeutet $2^2$.
+ $-6{,}5 = -110{,}1_2 = -1{,}101_2 \cdot 2^2$, als Bitmuster `0xC0D00000`.
+ $0{,}1$ wird zu `0x3DCCCCCD`: Die periodische Mantisse $1{,}1001\,1001\,1001…_2$ wird nach 23 Bit gerundet, gespeichert ist $0{,}100000001490116…$

Mit 23 Bit Mantisse sind etwa 7 Dezimalstellen genau. Bei jeder der tausend Additionen im Sketch oben wird gerundet; die Summe $99{,}99905$ liegt deshalb um fast $0{,}001$ neben $100$.

Der Sketch gibt die vier Byte einer `float`-Variablen als Ganzzahl in Hexadezimaldarstellung aus. `memcpy` kopiert dafür das Bitmuster unverändert in eine 32-Bit-Ganzzahl:

```cpp       float_bits.ino
void zeige(float f) {
  uint32_t bits;
  memcpy(&bits, &f, 4);          // dieselben 4 Byte als Ganzzahl lesen
  Serial.print(f, 4);
  Serial.print("  ->  0x");
  Serial.println(bits, HEX);
}

void setup() {
  Serial.begin(9600);
  zeige(-6.5);
  zeige(0.1);
  zeige(1.0);
}

void loop() {}
```
@AVR8js.sketch

**Welchen Wert hat das Exponentenfeld $e$ für die Zahl $1{,}0$?**

[[127]]
***************************************************************

$1{,}0 = 1{,}0 \cdot 2^0$, also $e - 127 = 0$ und $e = 127 = 01111111_2$. Mit $s = 0$ und $m = 0$ ergibt sich das Bitmuster `0x3F800000`, wie im Sketch.

***************************************************************

> Details zu Rundung, Null, Unendlich und NaN behandelt die Einführung in die Informatik. Für uns ist wichtig: Gleitkommazahlen brauchen ein eigenes, aufwendiges Rechenwerk. Was passiert, wenn ein Controller keines hat, sehen wir im ATmega328P.

### Wechsel zwischen Zahlensystemen mit Basis $2^n$

**Blockweise umrechnen**

Weil $8 = 2^3$ und $16 = 2^4$, entspricht jede Oktalziffer genau 3 Dualstellen und jede Hexadezimalziffer genau 4. Man teilt die Dualzahl vom Komma aus in Blöcke und füllt außen mit Nullen auf:

<!-- data-type="none" -->
| Dual - $2^1$  | Oktal - $2^3$     | Hexadezimal - $2^4$ |
| ------------- | ----------------- | ------------------- |
| $011,1011011$ | 011,101 101 1(00) | 0011,1011 011(0)    |
|               | 3,554             | 3,B6                |
| $1110,11011$  | 001 110,110 11(0) | 1110,1101 1(000)    |
|               | 16,66             | E,D8                |

Zwischen Systemen, deren Basis eine Potenz von 2 ist, rechnet man also blockweise um. Ins Dezimalsystem geht das nicht, weil 10 keine Potenz von 2 ist.

**Zahlensysteme im Programm**

In C und damit im Arduino-Code schreibt man Zahlen in verschiedenen Systemen mit einem Präfix. `Serial.print` kann sie auch in verschiedenen Systemen ausgeben:

```cpp       zahlensysteme.ino
void setup() {
  Serial.begin(9600);
  Serial.println(11);         // dezimal
  Serial.println(0x11);       // hexadezimal
  Serial.println(0b11);       // dual
  Serial.println(011);        // Achtung: führende 0 heißt oktal!

  Serial.println(214, BIN);   // Ausgabe dual
  Serial.println(214, OCT);   // Ausgabe oktal
  Serial.println(214, HEX);   // Ausgabe hexadezimal
}

void loop() {}
```
@AVR8js.sketch

**Was gibt `Serial.println(011);` aus?**

[[9]]
***************************************************************

Eine führende 0 macht in C aus der Zahl eine Oktalzahl: $11_8 = 1 \cdot 8 + 1 = 9$. Wer Zahlen in einer Tabelle mit führenden Nullen ausrichtet, `int t[] = {010, 020, 100};`, bekommt 8, 16 und 100.

***************************************************************

### Addition Binärer Zahlen

    --{{0}}--
Binär addieren Sie genauso wie in der Grundschule: Stelle für Stelle von rechts nach links, mit Übertrag. Neu ist nur, dass schon eins plus eins einen Übertrag erzeugt. Und weil das Register eine feste Breite hat, kann aus der höchsten Stelle ein Übertrag herausfallen.

Zwei $n$-stellige Dualzahlen $a$ und $b$ addiert man wie im Dezimalsystem stellenweise von rechts nach links. In jeder Stelle kann ein Übertrag (_Carry_) in die nächste Stelle entstehen. Ist die Summe $s = a + b \geq 2^n$, entsteht ein Übertrag aus der höchsten Stelle: Das Ergebnis passt nicht mehr in $n$ Bit.

<!-- data-type="none" style="table-layout: fixed; max-width:1000px;"-->
|            | $0$        | $0$        | $0$        | $1$        | $0$        | $1$        | $1$        | $1$           | A $(23)_{10}$ |
| ---------- | ---------- | ---------- | ---------- | ---------- | ---------- | ---------- | ---------- | ------------- | --------------------- |
| +          | $0$        | $1$        | $0$        | $1$        | $0$        | $1$        | $1$        | $0$           | B $(86)_{10}$ |
| @red($0$) | @blue($0$) | @blue($0$) | @blue($1$) | @blue($0$) | @blue($1$) | @blue($1$) | @blue($0$) | @blue( $0$  ) | @blue($Carry$)        |
|            | $0$        | $1$        | $1$        | $0$        | $1$        | $1$        | $0$        | $1$           | R $(109)_{10}$ |

Die blaue Zeile zeigt den Übertrag, der in die jeweilige Stelle hineinläuft, das rote Feld den Übertrag aus der höchsten Stelle. Hier ist er 0, das Ergebnis passt in 8 Bit.

> **Aufgabe:** Berechnen Sie binär die Summe aus $55$ und $214$ mit 8 Bit. Passt das Ergebnis?

<!--
style="width: 80%; min-width: 420px; max-width: 720px;"
-->
```ascii
  55 / 2 = 27    Rest   1   ^            214 / 2 = 107    Rest   0   ^
  27 / 2 = 13    Rest   1   |            107 / 2 =  53    Rest   1   |
  13 / 2 =  6    Rest   1   |             53 / 2 =  26    Rest   1   |
   6 / 2 =  3    Rest   0   |             26 / 2 =  13    Rest   0   |
   3 / 2 =  1    Rest   1   |             13 / 2 =   6    Rest   1   |
   1 / 2 =  0    Rest   1   |              6 / 2 =   3    Rest   0   |
                                           3 / 2 =   1    Rest   1   |
                                           1 / 2 =   0    Rest   1   |         .
```

    --{{1}}--
Die Summe ist größer als zweihundertfünfundfünfzig und passt nicht mehr in acht Bit. Die neunte Stelle fällt heraus und landet im Carry-Flag. Genau dieses Flag erlaubt es, lange Zahlen in mehreren Schritten zu addieren.

          {{1}}
********************************************************************************

<!-- data-type="none" style="table-layout: fixed; max-width:1000px;"-->
|     | $0$ | $0$ | $1$ | $1$ | $0$ | $1$ | $1$ | $1$ | A $(55)_{10}$  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ---------------------- |
| +   | $1$ | $1$ | $0$ | $1$ | $0$ | $1$ | $1$ | $0$ | B $(214)_{10}$ |
| @red($1$)   | @blue($1$)  | @blue($1$)  | @blue($1$)  | @blue($0$)  |@blue($1$)    | @blue($1$)   | @blue($0$)  |@blue( $0$  )    | @blue($Carry$)              |
|     | $0$ | $0$ | $0$ | $0$ | $1$ | $1$ | $0$ | $1$ | R $(269)_{10}$  |

$55 + 214 = 269 > 255$. In den 8 Bit steht $00001101_2 = 13 = 269 - 256$, die neunte Stelle landet im Übertrag. Der Prozessor muss das melden, damit das Programm reagieren kann: Dafür gibt es das **Carry-Flag** $C$.

Damit lassen sich auch längere Zahlen in Teilen addieren: Der Intel 4004 aus VL 01 rechnete mit 4 Bit. Eine 16-Bit-Zahl addierte er in vier Schritten und gab den Übertrag jedes Schritts über das Carry-Flag an den nächsten weiter. Der ATmega328P macht es mit 8 Bit genauso, dazu mehr am Ende der Vorlesung.

********************************************************************************

### Negative Zahlen

    --{{0}}--
Bisher hatten alle Zahlen kein Vorzeichen. Bevor wir eine Darstellung für negative Zahlen suchen, legen wir fest, was sie leisten soll.

          {{0-1}}
********************************************************************************

> „… aber wie hältst Du es mit den negativen Zahlen?“

Für eine Darstellung negativer Zahlen im Rechner wünschen wir uns:

| Kriterium                                   | Frage                                                                                  |
| ------------------------------------------- | -------------------------------------------------------------------------------------- |
| Einheitlichkeit von Addition & Subtraktion  | Können wir Subtraktion und Addition mit **einem** Rechenwerk umsetzen?                 |
| Eindeutigkeit                               | Hat jede Zahl, insbesondere die Null, genau ein Bitmuster?                             |
| Symmetrie                                   | Ist der darstellbare Bereich im Positiven wie im Negativen gleich groß?                |

********************************************************************************

    --{{1}}--
Der naheliegende Ansatz: Das höchste Bit ist das Vorzeichen, der Rest ist der Betrag. Das liest sich gut, hat aber zwei Nullen, und ein gewöhnlicher Addierer rechnet damit falsch, sobald eine negative Zahl beteiligt ist.

          {{1-2}}
********************************************************************************

**Intuitiver Ansatz – Betrag und Vorzeichen**

Das höchste Bit ist das Vorzeichen, die übrigen Bits sind der Betrag:

<!--
style="width: 80%; min-width: 420px; max-width: 720px;"
-->
```ascii
                  -56                                        56
    +---+---+---+---+---+---+---+---+      +---+---+---+---+---+---+---+---+
    | 1 | 0 | 1 | 1 | 1 | 0 | 0 | 0 |      | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 |
    +---+---+---+---+---+---+---+---+      +---+---+---+---+---+---+---+---+

        |                           |
        .-----------+  +------------.
                     \/
Vorzeichen         Betrag
                                                                              .
```

![Zahlenkreis für 4 Bit mit Betrag und Vorzeichen](./images/09_Arithmetik/Zahlenkreise_VB.png)<!-- style="width: 70%; max-width: 800px;" -->

Ein gewöhnlicher Addierer rechnet mit diesen Bitmustern falsch, sobald eine negative Zahl beteiligt ist:

<!--
style="width: 80%; min-width: 420px; max-width: 720px;"
-->
```ascii
  0101    5           1100    -4
+ 0001    1         + 0010    +2
-----------         ------------
  0110    6  ok       1110    -6  falsch, richtig wäre -2                      .
```

| Vorteile                                  | Nachteile                                                    |
| ----------------------------------------- | ------------------------------------------------------------ |
| + Vorzeichenwechsel durch ein Bit         | - zwei Nullen: $0000…0_2$ und $1000…0_2$                     |
|                                           | - Addition und Subtraktion brauchen unterschiedliche Rechenwerke |

********************************************************************************

    --{{2}}--
Eine bessere Idee kommt vom Kilometerzähler. Statt eine Zahl abzuziehen, addiert man ihr Komplement und wirft die Stelle weg, die überläuft. Dann genügt für Addition und Subtraktion derselbe Addierer.

          {{2-5}}
********************************************************************************

**Komplementdarstellung**

Die Idee kennen Sie vom Kilometerzähler: Mit drei Dezimalstellen ist $1000 \equiv 0$. Statt $345$ abzuziehen, kann man $1000 - 345 = 655$ addieren und die Tausenderstelle wegwerfen (Zehnerkomplement). Das Neunerkomplement $999 - 345 = 654$ bildet man ziffernweise ohne Übertrag, muss dafür aber 1 nachaddieren.

<!--
style="width: 80%; min-width: 420px; max-width: 720px;"
-->
```ascii
                         10er-Komplement             9er-Komplement
0  ------------------   ------------------         ------------------
        ||   |                ||   |                     ||   |
        ||   |                ||   |                     ||   |
        ||   |  345           ||   | 345                 ||   | 345
        ||   |                ||   |                     ||   |
    612 ||   |            612 ||   |                612  ||   |
        ||   :                ||   :  |                  ||   :  |
        ||   :                ||   :  |                  ||   :  |
        ||   :                ||   :  | 1000-345         ||   :  | 999-345
                               !      | 655               !      | 654
    612-345 = 267              !      |                   !      |
                        -------!---------          -------!---------
                               !                          !
                               !                          !
                        612 + 655 = (1)267          612 + 654 + 1 = (1)267     .
```

Im Dualsystem heißen die beiden Varianten **Zweierkomplement** und **Einerkomplement**.

********************************************************************************

    --{{3}}--
Das Einerkomplement ist die einfachste Variante: Man invertiert alle Bits. Schauen Sie auf den Zahlenkreis: Es gibt immer noch zwei Nullen.

          {{3-5}}
********************************************************************************

**Einerkomplement**

Eine negative Zahl entsteht, indem man **alle Bits invertiert**: $5 = 0101_2$, $-5 = 1010_2$.

![Zahlenkreis für 4 Bit im Einerkomplement](./images/09_Arithmetik/Zahlenkreise_1er.png)<!-- style="width: 70%; max-width: 800px;" -->

| Vorteile                                               | Nachteile                                                           |
| ------------------------------------------------------ | ------------------------------------------------------------------- |
| + Zahlenbereich symmetrisch zu 0                        | - zwei Nullen: $0000…0_2$ und $1111…1_2$                            |
| + Vorzeichenwechsel durch Invertieren aller Bits       | - Addierwerk aufwendiger: Ein Übertrag aus der höchsten Stelle muss unten wieder addiert werden |

********************************************************************************

    --{{4}}--
Das Zweierkomplement invertiert alle Bits und addiert eins. Damit verschwindet die zweite Null, und der Zahlenkreis läuft ohne Sprung durch. Am einfachsten liest man eine solche Zahl, wenn man dem höchsten Bit ein negatives Gewicht gibt.

          {{4-5}}
********************************************************************************

**Zweierkomplement**

Eine negative Zahl entsteht, indem man **alle Bits invertiert und 1 addiert**:

$$
-x = \overline{x} + 1
$$

$5 = 0101_2 \;\rightarrow\; \overline{0101} = 1010 \;\rightarrow\; 1010 + 1 = 1011_2 = -5$

![Zahlenkreis für 4 Bit im Zweierkomplement](./images/09_Arithmetik/Zahlenkreise_2er.png)<!-- style="width: 70%; max-width: 800px;" -->

Man kann das Zweierkomplement auch direkt lesen: Das höchste Bit hat das Gewicht $-2^{n-1}$, alle anderen Bits zählen positiv wie gewohnt.

$$
1011_2 = -8 + 0 + 2 + 1 = -5 \qquad\qquad 1100\,1000_2 = -128 + 64 + 8 = -56
$$

Das erklärt auch das Aufwärmen: $1111_2 = -8 + 4 + 2 + 1 = -1$. Wer $1111$ addiert, zieht 1 ab.

| Vorteile                                                          | Nachteile                                                                               |
| ----------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| + nur eine Null: $000…0_2$                                       | - Zahlenbereich asymmetrisch: $-2^{n-1}$ bis $2^{n-1}-1$, zu $-2^{n-1}$ gibt es kein positives Gegenstück |
| + Addition und Subtraktion mit demselben Addierwerk, ohne Korrektur | - Vorzeichenwechsel braucht Invertieren **und** eine Addition von 1                    |

********************************************************************************

    --{{5}}--
Zum Schluss die drei Darstellungen im Vergleich. Rechner verwenden heute praktisch nur noch das Zweierkomplement. Prüfen Sie mit den beiden Fragen, ob Sie es sicher anwenden können.

          {{5}}
********************************************************************************

**Zusammenfassung**

| Darstellung          | $-5$ mit 4 Bit | Nullen | Bereich mit 4 Bit | Addition                           |
| -------------------- | -------------- | ------ | ----------------- | ---------------------------------- |
| Betrag und Vorzeichen | $1101$        | 2      | $-7 … 7$          | eigenes Rechenwerk für Subtraktion |
| Einerkomplement      | $1010$         | 2      | $-7 … 7$          | Übertrag zurückführen              |
| Zweierkomplement     | $1011$         | 1      | $-8 … 7$          | gewöhnlicher Addierer              |

> **Merke:** Rechner stellen ganze Zahlen mit Vorzeichen im Zweierkomplement dar. Das höchste Bit hat das Gewicht $-2^{n-1}$; eine Zahl negiert man durch Invertieren aller Bits und Addition von 1. Mit $n$ Bit reicht der Bereich von $-2^{n-1}$ bis $2^{n-1}-1$.

**Wie lautet $-20$ als 8-Bit-Zahl im Zweierkomplement?**

[[11101100]]
<script>
  "@input".replace(/\s/g, "") === "11101100"
</script>
***************************************************************

$20 = 0001\,0100_2$, invertiert $1110\,1011_2$, plus 1: $1110\,1100_2$. Probe mit dem Gewicht des höchsten Bits: $-128 + 64 + 32 + 8 + 4 = -20$.

***************************************************************

**Welche Aussage stimmt für $1000\,0000_2$ im 8-Bit-Zweierkomplement?**

[( )] Es ist die „negative Null“.
[( )] Es ist $-0$ und $+128$ zugleich.
[(X)] Es ist $-128$; sein Zweierkomplement ist wieder $1000\,0000_2$.
***************************************************************

$-128 + 0 = -128$. Invertieren ergibt $0111\,1111_2$, plus 1 wieder $1000\,0000_2$. $-128$ ist also sein eigenes Negatives: Modulo $256$ gilt $-128 \equiv 128$. Weil $+128$ mit 8 Bit nicht darstellbar ist, liefert die Negation der kleinsten Zahl als einzige kein Ergebnis mit umgekehrtem Vorzeichen.

***************************************************************

> **Typische Fehlvorstellung:** „Für eine negative Zahl genügt es, das vorderste Bit auf 1 zu setzen.“ Das ist Betrag und Vorzeichen. Im Zweierkomplement ist $1000\,0101_2 = -128 + 5 = -123$, nicht $-5$.

********************************************************************************

### Überlauf bei arithmetischen Operationen

    --{{0}}--
Ein Register hat eine feste Zahl von Bits. Daraus folgt, dass manche Ergebnisse schlicht nicht hineinpassen. Wir sehen uns an, woran der Prozessor das erkennt, und zwar getrennt für Zahlen ohne und mit Vorzeichen.

Rechner arbeiten mit einer festen Wortbreite. Daraus folgt:

+ Kommazahlen haben eine begrenzte Genauigkeit (siehe Gleitkommazahlen),
+ Addition und Multiplikation rechnen modulo $2^n$: Das Ergebnis zweier 4-Bit-Zahlen passt nicht immer in 4 Bit, dann weicht das gespeicherte Ergebnis um ein Vielfaches von $2^n$ vom richtigen ab.

![Zahlenkreis für 4 Bit mit Überlauf](./images/09_Arithmetik/Zahlenkreise_Ueberlauf.png)<!-- style="width: 70%; max-width: 800px;" -->

```
             3 + 6 =                -3 + (-8) =

4 Bit          0011                   1101
             + 0110                 + 1000
             ------                 ------
               1001 = -7  falsch    (1)0101 = 5  falsch

5 Bit         00011                  11101
            + 00110                + 11000
             ------                 ------
              01001 = 9  richtig   (1)10101 = -11  richtig
```

Mit 5 Bit stimmen beide Ergebnisse, mit 4 Bit nicht. Bei fester Wortbreite kann also

+ die Summe zweier positiver Zahlen negativ erscheinen und
+ die Summe zweier negativer Zahlen positiv erscheinen.

Für die Operanden $a$, $b$ und das Ergebnis $s$ liegt ein Überlauf im Zweierkomplement genau dann vor, wenn

+ $a \geq 0$ und $b \geq 0$ und $s < 0$ oder
+ $a < 0$ und $b < 0$ und $s \geq 0$.

Haben $a$ und $b$ verschiedene Vorzeichen, liegt die Summe zwischen ihnen und kann nie überlaufen. Die Bedingung lässt sich also allein an den höchsten Bits $a_{n-1}$, $b_{n-1}$ und $s_{n-1}$ ablesen.

**Carry oder Overflow?**

Derselbe Addierer rechnet für Zahlen ohne und mit Vorzeichen. Ob ein Ergebnis falsch ist, hängt davon ab, wie wir die Bitmuster lesen. Deshalb meldet ein Prozessor zwei Signale:

+ **Carry $C$:** der Übertrag $c_n$ aus der höchsten Stelle. $C = 1$ heißt bei der Addition: Das Ergebnis ist **ohne Vorzeichen** gelesen falsch. (Bei der Subtraktion kehrt sich die Bedeutung um, siehe Addier-/Subtrahierwerk.)
+ **Overflow $V$:** meldet, dass das Ergebnis **mit Vorzeichen** gelesen falsch ist. Dafür kommt es auf das höchste Bit an, das Vorzeichenbit.

Zwei Beispiele mit 4 Bit. Jede Übertragsziffer steht über der Stelle, in die sie hineinläuft; $c_4$, der Übertrag **aus** dem Vorzeichenbit, steht links davor:

```
 Beispiel 1: 5 + 4              Beispiel 2: −3 + 6

   c4 c3 c2 c1                    c4 c3 c2 c1
    0  1  0  0                     1  1  0  0
       0  1  0  1   ( 5)              1  1  0  1   (−3)
     + 0  1  0  0   ( 4)            + 0  1  1  0   ( 6)
     ------------                   ------------
       1  0  0  1   (−7) ✗            0  0  1  1   ( 3) ✓

   c3 = 1, c4 = 0 → V = 1          c3 = 1, c4 = 1 → V = 0
```

+ **Beispiel 1:** In das Vorzeichenbit läuft eine 1 hinein, aber keine heraus. Das Vorzeichen kippt fälschlich auf „negativ“.
+ **Beispiel 2:** In das Vorzeichenbit läuft eine 1 hinein und auch wieder heraus. Das Vorzeichen wechselt korrekt von „negativ“ auf „positiv“, der Übertrag $c_4$ fällt weg.

Das Vorzeichen ist also genau dann verfälscht, wenn der Übertrag **in** die höchste Stelle und der Übertrag **aus** ihr verschieden sind:

$$
V = c_n \oplus c_{n-1} \qquad \text{(mit 4 Bit: } V = c_4 \oplus c_3\text{)}
$$

Warum gerade $c_n \oplus c_{n-1}$? Die höchste Stelle rechnet $s_{n-1} = a_{n-1} \oplus b_{n-1} \oplus c_{n-1}$, ihr Übertrag $c_n$ ist die Mehrheit aus $a_{n-1}$, $b_{n-1}$ und $c_{n-1}$. Die höchsten Bits sind die Vorzeichen, damit ergeben sich drei Fälle:

<!-- data-type="none" -->
| Vorzeichenbits $a_{n-1}$, $b_{n-1}$ | $c_n$     | $s_{n-1}$  | Überlauf laut Vorzeichenregel           | $c_n \oplus c_{n-1}$ |
| ---------------------------------- | --------- | ---------- | --------------------------------------- | -------------------- |
| beide 0 ($a, b \geq 0$)            | 0         | $c_{n-1}$  | wenn $s < 0$, also $c_{n-1} = 1$        | $c_{n-1}$            |
| beide 1 ($a, b < 0$)               | 1         | $c_{n-1}$  | wenn $s \geq 0$, also $c_{n-1} = 0$     | $\overline{c_{n-1}}$ |
| verschieden                        | $c_{n-1}$ | $\overline{c_{n-1}}$ | nie                         | 0                    |

In allen drei Fällen ist die Spalte $c_n \oplus c_{n-1}$ genau dann 1, wenn ein Überlauf vorliegt. Der Prozessor braucht dafür nur ein einziges XOR an den beiden obersten Überträgen, wie in der Simulation des Addier-/Subtrahierwerks.

<!-- data-type="none" -->
| Rechnung (4 Bit)  | Ergebnis | ohne Vorzeichen     | mit Vorzeichen       | $C$ | $V$ |
| ----------------- | -------- | ------------------- | -------------------- | --- | --- |
| $0011 + 0110$     | $1001$   | $3 + 6 = 9$ ✓       | $3 + 6 = -7$ ✗       | 0   | 1   |
| $1101 + 1000$     | $0101$   | $13 + 8 = 5$ ✗      | $-3 + (-8) = 5$ ✗    | 1   | 1   |
| $1101 + 0110$     | $0011$   | $13 + 6 = 3$ ✗      | $-3 + 6 = 3$ ✓       | 1   | 0   |
| $0010 + 0011$     | $0101$   | $2 + 3 = 5$ ✓       | $2 + 3 = 5$ ✓        | 0   | 0   |

**Sie addieren mit 4 Bit $0101 + 0100$. Was melden die beiden Signale?**

[( )] $C = 1$, $V = 0$
[(X)] $C = 0$, $V = 1$
[( )] $C = 1$, $V = 1$
[( )] $C = 0$, $V = 0$
***************************************************************

$0101 + 0100 = 1001$. Stelle 2 rechnet $1 + 1 = 10_2$, also läuft ein Übertrag $c_3 = 1$ **in** die höchste Stelle. Diese rechnet $0 + 0 + 1 = 1$ ohne Übertrag **aus** ihr heraus, $c_4 = 0$. Damit ist $C = c_4 = 0$: Ohne Vorzeichen ist $5 + 4 = 9$ richtig. Und $V = c_4 \oplus c_3 = 0 \oplus 1 = 1$: Mit Vorzeichen gelesen ergibt $5 + 4$ hier $-7$, falsch.

***************************************************************

> **Typische Fehlvorstellung:** „Ein Übertrag aus der höchsten Stelle zeigt immer ein falsches Ergebnis an.“ Für Zahlen mit Vorzeichen stimmt das nicht: $-3 + 6$ erzeugt $C = 1$ und ist richtig. Ob $C$ oder $V$ zählt, entscheidet allein, wie das Programm die Bitmuster liest.

> **Merke:** Dasselbe Addierwerk rechnet für Zahlen ohne und mit Vorzeichen. Für Zahlen ohne Vorzeichen meldet $C$ den Überlauf, für Zahlen im Zweierkomplement $V = c_n \oplus c_{n-1}$.

## Schaltnetze für arithmetische Operationen

    --{{0}}--
Jetzt bauen wir die Rechnungen als Schaltnetze. Wir beginnen mit einem einzigen Bit und erweitern dann auf ganze Register mit 8 bis 64 Bit.

Für ein einzelnes Bit sind die Grundrechenarten einfache Gatter:

<!-- data-type="none" -->
| $A$ | $B$ | Addition    | Subtraktion $A - B$ | Multiplikation |
| --- | --- | ----------- | -------------------- | -------------- |
| 0   | 0   | $0$         | $0$                  | $0$            |
| 0   | 1   | $1$         | $1$ (Borgen)         | $0$            |
| 1   | 0   | $1$         | $1$                  | $0$            |
| 1   | 1   | $0$ (Übertrag) | $0$               | $1$            |
|     |     | ![XOR-Gatter](./images/04_Schaltnetze/188px-Xor-gate-en.svg.png) | ![XOR-Gatter](./images/04_Schaltnetze/188px-Xor-gate-en.svg.png) | ![UND-Gatter](./images/04_Schaltnetze/188px-Logic-gate-and-us.svg.png) |
|     |     | XOR         | XOR                  | UND            |

Das Ergebnisbit ist bei Addition und Subtraktion dasselbe XOR. Was fehlt, ist der Übertrag in die nächste Stelle.



**Halbaddierer**

Der Halbaddierer berechnet zur Summe $S$ auch den Übertrag $C$:

<section style="display: flex; flex-wrap: wrap; justify-content: space-between;">

<div style="flex: 1 1 100%;">

Erweiterte Wahrheitstabelle

<!-- data-type="none" -->
| $A$ | $B$ | $S$ | $C$ |
| --- | --- | --- | --- |
| 0   | 0   | 0   | 0   |
| 0   | 1   | 1   | 0   |
| 1   | 0   | 1   | 0   |
| 1   | 1   | 0   | 1   |

</div>
<div style="flex: 1 1 36%; min-width: 16rem;">

Gleichungen

$$
\begin{aligned}
S &= \overline{A}  \cdot B + A  \cdot \overline{B} = A \oplus B \\
C &= A \cdot B
\end{aligned}
$$
</div>

</section>

Als Schaltnetz und als Symbol:

<section style="display: flex; flex-wrap: wrap; align-items: center; gap: 3rem;">

<div style="width: 45%;">

![Halbaddierer aus XOR- und UND-Gatter](./images/09_Arithmetik/Half_Adder.svg.png)

</div>
<div style="width: 10%;">

![Schaltsymbol des Halbaddierers](./images/09_Arithmetik/Half_Adder_Symbol.png)

</div>

</section>

```json @DigiSim.evalJson
{"router":"manhattan","devices":{"a":{"label":"a","type":"Button","propagation":0,"position":{"x":15,"y":0}},"b":{"label":"b","type":"Button","propagation":0,"position":{"x":15,"y":50}},"s":{"label":"s","type":"Lamp","propagation":1,"position":{"x":315,"y":45}},"cout":{"label":"cout","type":"Lamp","propagation":1,"position":{"x":315,"y":0}},"xor":{"label":"a xor b","type":"Xor","propagation":1,"bits":1,"position":{"x":160,"y":50}},"and":{"label":"a and b","type":"And","propagation":1,"bits":1,"position":{"x":155,"y":-5}}},"connectors":[{"from":{"id":"a","port":"out"},"to":{"id":"and","port":"in1"}},{"from":{"id":"b","port":"out"},"to":{"id":"and","port":"in2"}},{"from":{"id":"and","port":"out"},"to":{"id":"cout","port":"in"}},{"from":{"id":"a","port":"out"},"to":{"id":"xor","port":"in1"}},{"from":{"id":"b","port":"out"},"to":{"id":"xor","port":"in2"}},{"from":{"id":"xor","port":"out"},"to":{"id":"s","port":"in"}}],"subcircuits":{}}
```

Für die niedrigste Stelle genügt der Halbaddierer. Ab der zweiten Stelle kommt aber ein Übertrag von rechts hinzu: Dann sind **drei** Bits zu addieren.



**Volladdierer**

Der Volladdierer (_Full Adder_) addiert in Stelle $i$ die Bits $a_i$, $b_i$ und den ankommenden Übertrag $c_i$. Er liefert die Summe $s_i$ und den Übertrag $c_{i+1}$ in die nächste Stelle. In den Abbildungen heißen die Anschlüsse $A$, $B$, $C_{in}$, $S$ und $C_{out}$.

<section style="display: flex; flex-wrap: wrap; justify-content: space-between;">

<div style="flex: 1 1 100%;">

Erweiterte Wahrheitstabelle

<!-- data-type="none" -->
| $a_i$ | $b_i$ | $c_{i}$ | $s_i$ | $c_{i+1}$ |
| ----- | ----- | ------- | ----- | --------- |
| 0     | 0     | 0       | 0     | 0         |
| 0     | 0     | 1       | 1     | 0         |
| 0     | 1     | 0       | 1     | 0         |
| 0     | 1     | 1       | 0     | 1         |
| 1     | 0     | 0       | 1     | 0         |
| 1     | 0     | 1       | 0     | 1         |
| 1     | 1     | 0       | 0     | 1         |
| 1     | 1     | 1       | 1     | 1         |

</div>
<div style="flex: 1 1 36%; min-width: 16rem;">

Gleichungen

$$
\begin{aligned}
s_i &= a_i \oplus b_i \oplus c_i\\
c_{i+1} &= \overline{a_i}b_i c_i + a_i\overline{b_i}c_i + a_ib_i\overline{c_i} + a_ib_ic_i \\
        &= (\overline{a_i}b_i + a_i\overline{b_i})\,c_i + a_ib_i \\
        &= (a_i \oplus b_i)\,c_i + a_ib_i \\
c_{i+1} &= (a_i + b_i)\,c_i + a_ib_i \\
\end{aligned}
$$

</div>

</section>

$c_{i+1}$ ist die **Mehrheitsfunktion**: Der Übertrag ist 1, wenn mindestens zwei der drei Eingänge 1 sind. Sie kennen sie aus Übung 1.

**Die beiden letzten Gleichungen für $c_{i+1}$ unterscheiden sich nur durch $\oplus$ und $+$. Warum sind sie trotzdem gleich?**

[( )] Weil $\oplus$ und $+$ in der Booleschen Algebra dasselbe bedeuten.
[(X)] Weil sie sich nur für $a_i = b_i = 1$ unterscheiden, und dann ist $c_{i+1}$ wegen des Terms $a_ib_i$ ohnehin 1.
[( )] Sie sind nicht gleich; die zweite Gleichung ist ein Näherungswert.
***************************************************************

$a_i \oplus b_i$ und $a_i + b_i$ sind nur bei $a_i = b_i = 1$ verschieden. Dann ist aber $a_ib_i = 1$, und $c_{i+1}$ ist in beiden Gleichungen 1. Die Begründung steht im nächsten Absatz.

***************************************************************

**Warum dürfen wir $\oplus$ durch $+$ ersetzen?** Vergleichen Sie die beiden Klammern Zeile für Zeile:

<!-- data-type="none" -->
| $a_i$ | $b_i$ | $a_i \oplus b_i$ | $a_i + b_i$ | $a_ib_i$ |
| ----- | ----- | ---------------- | ----------- | -------- |
| 0     | 0     | 0                | 0           | 0        |
| 0     | 1     | 1                | 1           | 0        |
| 1     | 0     | 1                | 1           | 0        |
| 1     | 1     | **0**            | **1**       | **1**    |

In den ersten drei Zeilen sind beide Klammern gleich, also auch beide Gleichungen. Nur in der letzten Zeile unterscheiden sie sich, und genau dort ist der zweite Summand $a_ib_i = 1$. Ein ODER mit einer 1 ergibt immer 1 ($x + 1 = 1$), der Wert der Klammer spielt dann keine Rolle. Allgemein gilt: Man darf einen Term ändern, solange sich das nur in Fällen auswirkt, in denen ein anderer Summand die Funktion ohnehin auf 1 setzt.

Welche Form man nimmt, hängt vom Aufbau ab:

+ Mit $\oplus$ lässt sich das XOR, das für $s_i = (a_i \oplus b_i) \oplus c_i$ ohnehin gebraucht wird, mitbenutzen. So entsteht der Volladdierer aus zwei Halbaddierern und einem ODER (Abbildung rechts).
+ Mit $+$ genügt für den Übertrag ein ODER, das einfacher und schneller ist als ein XOR. Beim Carry-Look-Ahead-Addierer dürfen Sie deshalb $P_i$ wahlweise so bilden.

<section style="display: flex; flex-wrap: wrap; align-items: center; gap: 3rem;">

<div style="width: 50%;">

![Volladdierer aus Gattern](./images/09_Arithmetik/Full_Adder.svg.png)

</div>
<div style="width: 14%;">

![Volladdierer aus zwei Halbaddierern und einem ODER](./images/09_Arithmetik/Full_Adder_Symbol_2HA.png)

</div>

</section>

```json @DigiSim.evalJson
{"router":"manhattan","devices":{"a":{"label":"a","type":"Button","propagation":0,"position":{"x":15,"y":0}},"b":{"label":"b","type":"Button","propagation":0,"position":{"x":15,"y":50}},"cin":{"label":"cin","type":"Button","propagation":0,"position":{"x":15,"y":100}},"s":{"label":"s","type":"Lamp","propagation":1,"position":{"x":470,"y":70}},"cout":{"label":"cout","type":"Lamp","propagation":1,"position":{"x":540,"y":-5}},"xor1":{"label":"a xor b","type":"Xor","propagation":1,"bits":1,"position":{"x":140,"y":20}},"xor2":{"label":"(a xor b) xor cin","type":"Xor","propagation":1,"bits":1,"position":{"x":275,"y":75}},"and1":{"label":"(a xor b) and cin","type":"And","propagation":1,"bits":1,"position":{"x":290,"y":25}},"and2":{"label":"a and b","type":"And","propagation":1,"bits":1,"position":{"x":210,"y":-25}},"or":{"label":"((a xor b) and cin) or (a and b)","type":"Or","propagation":1,"bits":1,"position":{"x":380,"y":-30}}},"connectors":[{"from":{"id":"xor2","port":"out"},"to":{"id":"s","port":"in"}},{"from":{"id":"xor1","port":"out"},"to":{"id":"xor2","port":"in1"}},{"from":{"id":"cin","port":"out"},"to":{"id":"xor2","port":"in2"}},{"from":{"id":"a","port":"out"},"to":{"id":"xor1","port":"in1"}},{"from":{"id":"b","port":"out"},"to":{"id":"xor1","port":"in2"}},{"from":{"id":"cin","port":"out"},"to":{"id":"and1","port":"in2"},"vertices":[{"x":225,"y":115}]},{"from":{"id":"xor1","port":"out"},"to":{"id":"and1","port":"in1"}},{"from":{"id":"a","port":"out"},"to":{"id":"and2","port":"in1"}},{"from":{"id":"b","port":"out"},"to":{"id":"and2","port":"in2"},"vertices":[{"x":105,"y":25}]},{"from":{"id":"and1","port":"out"},"to":{"id":"or","port":"in2"}},{"from":{"id":"and2","port":"out"},"to":{"id":"or","port":"in1"}},{"from":{"id":"or","port":"out"},"to":{"id":"cout","port":"in"}}],"subcircuits":{}}
```


## Umsetzung von Addierwerken

    --{{0}}--
Für zwei Zahlen mit n Bit schalten wir n Volladdierer hintereinander. Der Übertrag jeder Stelle ist der Eingang der nächsten. Genau diese Kette begrenzt die Geschwindigkeit.

Für die Addition zweier $n$-Bit-Zahlen verkettet man $n$ Volladdierer. Der Übertrag $c_{i+1}$ jeder Stelle ist der Übertragseingang der nächsten:

![Ripple-Carry-Addierer aus vier Volladdierern](./images/09_Arithmetik/Ripple-carry-adder.svg.png)<!-- style="width: 100%; max-width: 800px;" --> [^3]

[^3]: Mik81, Carry-Ripple Addierer, [Link](https://commons.wikimedia.org/wiki/File:Ripple-carry-adder.svg)

Der Übertrag läuft von Stelle zu Stelle durch („to ripple“, plätschern), daher der Name **Ripple-Carry-Addierer**. Jede Stufe muss auf den Übertrag der vorigen warten, die Laufzeit wächst linear mit $n$.

In der Simulation sind vier Volladdierer als Kästen „VA“ verkettet, oben die niedrigste Stelle VA0; der Übertrag läuft von oben nach unten. Jedes Gatter im Kasten braucht 0,2 s. Darunter rechnet der Baustein „Addition“ dieselbe Summe ohne Verzögerung. Tragen Sie $A = 7$ und $B = 0$ ein (Enter) und ändern Sie dann $B$ auf 1.

```json @DigiSim.evalJson
{"router":"manhattan","devices":{"A":{"type":"NumEntry","label":"A","bits":4,"numbase":"dec","propagation":0,"position":{"x":0,"y":60}},"B":{"type":"NumEntry","label":"B","bits":4,"numbase":"dec","propagation":0,"position":{"x":0,"y":300}},"ua":{"type":"BusUngroup","groups":[1,1,1,1],"propagation":0,"position":{"x":100,"y":60}},"ub":{"type":"BusUngroup","groups":[1,1,1,1],"propagation":0,"position":{"x":100,"y":300}},"c0":{"type":"Constant","constant":"0","propagation":0,"position":{"x":210,"y":-60}},"va0":{"type":"Subcircuit","celltype":"VA","label":"VA0","position":{"x":300,"y":0}},"va1":{"type":"Subcircuit","celltype":"VA","label":"VA1","position":{"x":300,"y":120}},"va2":{"type":"Subcircuit","celltype":"VA","label":"VA2","position":{"x":300,"y":240}},"va3":{"type":"Subcircuit","celltype":"VA","label":"VA3","position":{"x":300,"y":360}},"gs":{"type":"BusGroup","groups":[1,1,1,1],"propagation":0,"position":{"x":470,"y":170}},"gs5":{"type":"BusGroup","groups":[4,1],"propagation":0,"position":{"x":530,"y":200}},"sd":{"type":"NumDisplay","label":"Summe (Volladdierer)","bits":5,"numbase":"dec","propagation":0,"position":{"x":610,"y":170}},"sbin":{"type":"NumDisplay","label":"binär","bits":5,"numbase":"bin","propagation":0,"position":{"x":610,"y":250}},"add":{"type":"Addition","label":"Addition","bits":{"in1":4,"in2":4,"out":5},"propagation":0,"position":{"x":300,"y":540}},"ad":{"type":"NumDisplay","label":"Summe (Baustein)","bits":5,"numbase":"dec","propagation":0,"position":{"x":610,"y":545}}},"connectors":[{"from":{"id":"A","port":"out"},"to":{"id":"ua","port":"in"}},{"from":{"id":"B","port":"out"},"to":{"id":"ub","port":"in"}},{"from":{"id":"ua","port":"out0"},"to":{"id":"va0","port":"a"}},{"from":{"id":"ub","port":"out0"},"to":{"id":"va0","port":"b"}},{"from":{"id":"c0","port":"out"},"to":{"id":"va0","port":"cin"}},{"from":{"id":"ua","port":"out1"},"to":{"id":"va1","port":"a"}},{"from":{"id":"ub","port":"out1"},"to":{"id":"va1","port":"b"}},{"from":{"id":"va0","port":"cout"},"to":{"id":"va1","port":"cin"}},{"from":{"id":"ua","port":"out2"},"to":{"id":"va2","port":"a"}},{"from":{"id":"ub","port":"out2"},"to":{"id":"va2","port":"b"}},{"from":{"id":"va1","port":"cout"},"to":{"id":"va2","port":"cin"}},{"from":{"id":"ua","port":"out3"},"to":{"id":"va3","port":"a"}},{"from":{"id":"ub","port":"out3"},"to":{"id":"va3","port":"b"}},{"from":{"id":"va2","port":"cout"},"to":{"id":"va3","port":"cin"}},{"from":{"id":"va0","port":"s"},"to":{"id":"gs","port":"in0"}},{"from":{"id":"va1","port":"s"},"to":{"id":"gs","port":"in1"}},{"from":{"id":"va2","port":"s"},"to":{"id":"gs","port":"in2"}},{"from":{"id":"va3","port":"s"},"to":{"id":"gs","port":"in3"}},{"from":{"id":"gs","port":"out"},"to":{"id":"gs5","port":"in0"}},{"from":{"id":"va3","port":"cout"},"to":{"id":"gs5","port":"in1"}},{"from":{"id":"gs5","port":"out"},"to":{"id":"sd","port":"in"}},{"from":{"id":"gs5","port":"out"},"to":{"id":"sbin","port":"in"}},{"from":{"id":"A","port":"out"},"to":{"id":"add","port":"in1"}},{"from":{"id":"B","port":"out"},"to":{"id":"add","port":"in2"}},{"from":{"id":"add","port":"out"},"to":{"id":"ad","port":"in"}}],"subcircuits":{"VA":{"devices":{"a":{"type":"Input","net":"a","bits":1,"position":{"x":0,"y":0}},"b":{"type":"Input","net":"b","bits":1,"position":{"x":0,"y":60}},"cin":{"type":"Input","net":"cin","bits":1,"position":{"x":0,"y":140}},"x1":{"type":"Xor","propagation":20,"position":{"x":120,"y":20}},"x2":{"type":"Xor","propagation":20,"position":{"x":260,"y":100}},"g":{"type":"And","propagation":20,"position":{"x":120,"y":-60}},"p":{"type":"And","propagation":20,"position":{"x":260,"y":20}},"o":{"type":"Or","propagation":20,"position":{"x":380,"y":-30}},"s":{"type":"Output","net":"s","bits":1,"position":{"x":500,"y":100}},"cout":{"type":"Output","net":"cout","bits":1,"position":{"x":500,"y":-30}}},"connectors":[{"from":{"id":"a","port":"out"},"to":{"id":"x1","port":"in1"}},{"from":{"id":"b","port":"out"},"to":{"id":"x1","port":"in2"}},{"from":{"id":"x1","port":"out"},"to":{"id":"x2","port":"in1"}},{"from":{"id":"cin","port":"out"},"to":{"id":"x2","port":"in2"}},{"from":{"id":"a","port":"out"},"to":{"id":"g","port":"in1"}},{"from":{"id":"b","port":"out"},"to":{"id":"g","port":"in2"}},{"from":{"id":"x1","port":"out"},"to":{"id":"p","port":"in1"}},{"from":{"id":"cin","port":"out"},"to":{"id":"p","port":"in2"}},{"from":{"id":"g","port":"out"},"to":{"id":"o","port":"in1"}},{"from":{"id":"p","port":"out"},"to":{"id":"o","port":"in2"}},{"from":{"id":"x2","port":"out"},"to":{"id":"s","port":"in"}},{"from":{"id":"o","port":"out"},"to":{"id":"cout","port":"in"}}]}}}
```

Die Anzeige springt bei $7 + 1$ über $6$, $4$ und $0$ auf $8$, das Ergebnis steht erst nach etwa 1,4 s fest. Dasselbe Bild kennen Sie vom asynchronen Zähler aus VL 08: Dort lief eine Kippkette durch die Flip-Flops, hier läuft der Übertrag durch die Volladdierer. Auch die UND-Kette des synchronen Zählers aus VL 08 ist nichts anderes als diese Übertragskette, für den Sonderfall $B = 0001$.

**Für welche Rechnung dauert es am längsten, bis das Ergebnis feststeht?**

[(X)] $15 + 1$
[( )] $8 + 8$
[( )] $5 + 2$
[( )] $0 + 0$
***************************************************************

Bei $15 + 1$ erzeugt die niedrigste Stelle einen Übertrag, und jede weitere Stelle reicht ihn weiter, bis zum Übertrag aus der höchsten Stelle: $15 + 1 = 16$. Bei $8 + 8$ entsteht der Übertrag erst in der höchsten Stelle, bei $5 + 2$ gar keiner. Die Laufzeit hängt also von den Zahlen ab, und die Schaltung muss für den ungünstigsten Fall ausgelegt werden: Den Takt des Prozessors bestimmt der längste Weg (VL 07).

***************************************************************

### Umsetzung eines Addier-/Subtrahier-Werkes

    --{{0}}--
Wir wollen mit einem einzigen Addierwerk addieren und subtrahieren. Das Zweierkomplement sagt uns, wie: Minus B ist B invertiert plus eins. Überlegen Sie, welche Gatter Sie vor die Volladdierer setzen müssen.

Ein 4-Bit-Werk soll $A + B$ und $A - B$ berechnen. Im Zweierkomplement gilt

$$
A - B = A + (-B) = A + \overline{B} + 1.
$$

> **Aufgabe:** Entwerfen Sie die externe Beschaltung! Ein Steuereingang $SUB$ soll zwischen Addition ($SUB = 0$) und Subtraktion ($SUB = 1$) umschalten.

![Vorlage: vier verkettete Volladdierer mit offenen Eingängen](./images/09_Arithmetik/Subtractor_template.png)<!-- style="width: 100%; max-width: 800px;" -->

    --{{1}}--
Die Lösung braucht nur vier XOR-Gatter und eine Leitung. Das XOR invertiert B, wenn SUB eins ist, und SUB am Übertragseingang liefert das plus eins. Achten Sie darauf, dass sich bei der Subtraktion die Bedeutung des Carry-Flags umkehrt.

          {{1}}
********************************************************************************

![Lösung: XOR-Gatter vor den B-Eingängen, SUB am Übertragseingang der niedrigsten Stelle](./images/09_Arithmetik/Subtractor_Final.png)<!-- style="width: 100%; max-width: 800px;" -->

+ Vor jedem $b_i$ sitzt ein XOR mit $SUB$: $b_i \oplus 0 = b_i$, $b_i \oplus 1 = \overline{b_i}$. Das XOR ist ein steuerbarer Inverter.
+ $SUB$ liegt zusätzlich am Übertragseingang $c_0$ der niedrigsten Stelle und liefert das „$+1$“.

Bei der Subtraktion kehrt sich die Bedeutung von $C$ um. Der Addierer rechnet $A + \overline{B} + 1 = A - B + 2^n$, und ein Übertrag aus der höchsten Stelle entsteht genau dann, wenn $A \geq B$ ist (ohne Vorzeichen gelesen). $C = 1$ heißt also „kein Borgen“, das Ergebnis stimmt; $C = 0$ heißt „Borgen“, ohne Vorzeichen ist das Ergebnis falsch. Viele Prozessoren, auch der ATmega328P, speichern bei der Subtraktion deshalb das invertierte Signal im Carry-Flag: Dort bedeutet $C = 1$ „Borgen“. Für $V$ ändert sich nichts.

********************************************************************************

### Addier-/Subtrahier-Werk in der Simulation

In der Simulation zeigen zwei Anzeigen dasselbe Ergebnis einmal mit und einmal ohne Vorzeichen gelesen. Die Lampen zeigen den Übertrag $C = c_4$ und den Überlauf $V = c_4 \oplus c_3$. Tragen Sie $A$ und $B$ als Zahlen mit Vorzeichen von $-8$ bis $7$ ein (Eingabe mit Enter bestätigen).

```json @DigiSim.evalJson
{"router":"manhattan","devices":{"A":{"type":"NumEntry","label":"A","bits":4,"numbase":"dec2c","propagation":0,"position":{"x":0,"y":60}},"B":{"type":"NumEntry","label":"B","bits":4,"numbase":"dec2c","propagation":0,"position":{"x":0,"y":300}},"ua":{"type":"BusUngroup","groups":[1,1,1,1],"propagation":0,"position":{"x":100,"y":60}},"ub":{"type":"BusUngroup","groups":[1,1,1,1],"propagation":0,"position":{"x":100,"y":300}},"sub":{"type":"Button","label":"SUB","propagation":0,"position":{"x":170,"y":-80}},"va0":{"type":"Subcircuit","celltype":"VA","label":"VA0","position":{"x":360,"y":0}},"x0":{"type":"Xor","propagation":0,"position":{"x":240,"y":40}},"va1":{"type":"Subcircuit","celltype":"VA","label":"VA1","position":{"x":360,"y":120}},"x1":{"type":"Xor","propagation":0,"position":{"x":240,"y":160}},"va2":{"type":"Subcircuit","celltype":"VA","label":"VA2","position":{"x":360,"y":240}},"x2":{"type":"Xor","propagation":0,"position":{"x":240,"y":280}},"va3":{"type":"Subcircuit","celltype":"VA","label":"VA3","position":{"x":360,"y":360}},"x3":{"type":"Xor","propagation":0,"position":{"x":240,"y":400}},"gs":{"type":"BusGroup","groups":[1,1,1,1],"propagation":0,"position":{"x":530,"y":170}},"sb":{"type":"NumDisplay","label":"binär","bits":4,"numbase":"bin","propagation":0,"position":{"x":610,"y":110}},"sd":{"type":"NumDisplay","label":"mit Vorzeichen","bits":4,"numbase":"dec2c","propagation":0,"position":{"x":610,"y":180}},"su":{"type":"NumDisplay","label":"ohne Vorzeichen","bits":4,"numbase":"dec","propagation":0,"position":{"x":610,"y":250}},"C":{"type":"Lamp","label":"C","propagation":0,"position":{"x":630,"y":370}},"vx":{"type":"Xor","propagation":0,"position":{"x":530,"y":440}},"V":{"type":"Lamp","label":"V","propagation":0,"position":{"x":630,"y":445}}},"connectors":[{"from":{"id":"A","port":"out"},"to":{"id":"ua","port":"in"}},{"from":{"id":"B","port":"out"},"to":{"id":"ub","port":"in"}},{"from":{"id":"ua","port":"out0"},"to":{"id":"va0","port":"a"}},{"from":{"id":"ub","port":"out0"},"to":{"id":"x0","port":"in1"}},{"from":{"id":"sub","port":"out"},"to":{"id":"x0","port":"in2"}},{"from":{"id":"x0","port":"out"},"to":{"id":"va0","port":"b"}},{"from":{"id":"sub","port":"out"},"to":{"id":"va0","port":"cin"}},{"from":{"id":"ua","port":"out1"},"to":{"id":"va1","port":"a"}},{"from":{"id":"ub","port":"out1"},"to":{"id":"x1","port":"in1"}},{"from":{"id":"sub","port":"out"},"to":{"id":"x1","port":"in2"}},{"from":{"id":"x1","port":"out"},"to":{"id":"va1","port":"b"}},{"from":{"id":"va0","port":"cout"},"to":{"id":"va1","port":"cin"}},{"from":{"id":"ua","port":"out2"},"to":{"id":"va2","port":"a"}},{"from":{"id":"ub","port":"out2"},"to":{"id":"x2","port":"in1"}},{"from":{"id":"sub","port":"out"},"to":{"id":"x2","port":"in2"}},{"from":{"id":"x2","port":"out"},"to":{"id":"va2","port":"b"}},{"from":{"id":"va1","port":"cout"},"to":{"id":"va2","port":"cin"}},{"from":{"id":"ua","port":"out3"},"to":{"id":"va3","port":"a"}},{"from":{"id":"ub","port":"out3"},"to":{"id":"x3","port":"in1"}},{"from":{"id":"sub","port":"out"},"to":{"id":"x3","port":"in2"}},{"from":{"id":"x3","port":"out"},"to":{"id":"va3","port":"b"}},{"from":{"id":"va2","port":"cout"},"to":{"id":"va3","port":"cin"}},{"from":{"id":"va0","port":"s"},"to":{"id":"gs","port":"in0"}},{"from":{"id":"va1","port":"s"},"to":{"id":"gs","port":"in1"}},{"from":{"id":"va2","port":"s"},"to":{"id":"gs","port":"in2"}},{"from":{"id":"va3","port":"s"},"to":{"id":"gs","port":"in3"}},{"from":{"id":"gs","port":"out"},"to":{"id":"sd","port":"in"}},{"from":{"id":"gs","port":"out"},"to":{"id":"su","port":"in"}},{"from":{"id":"gs","port":"out"},"to":{"id":"sb","port":"in"}},{"from":{"id":"va3","port":"cout"},"to":{"id":"C","port":"in"}},{"from":{"id":"va3","port":"cout"},"to":{"id":"vx","port":"in1"}},{"from":{"id":"va2","port":"cout"},"to":{"id":"vx","port":"in2"}},{"from":{"id":"vx","port":"out"},"to":{"id":"V","port":"in"}}],"subcircuits":{"VA":{"devices":{"a":{"type":"Input","net":"a","bits":1,"position":{"x":0,"y":0}},"b":{"type":"Input","net":"b","bits":1,"position":{"x":0,"y":60}},"cin":{"type":"Input","net":"cin","bits":1,"position":{"x":0,"y":140}},"x1":{"type":"Xor","propagation":1,"position":{"x":120,"y":20}},"x2":{"type":"Xor","propagation":1,"position":{"x":260,"y":100}},"g":{"type":"And","propagation":1,"position":{"x":120,"y":-60}},"p":{"type":"And","propagation":1,"position":{"x":260,"y":20}},"o":{"type":"Or","propagation":1,"position":{"x":380,"y":-30}},"s":{"type":"Output","net":"s","bits":1,"position":{"x":500,"y":100}},"cout":{"type":"Output","net":"cout","bits":1,"position":{"x":500,"y":-30}}},"connectors":[{"from":{"id":"a","port":"out"},"to":{"id":"x1","port":"in1"}},{"from":{"id":"b","port":"out"},"to":{"id":"x1","port":"in2"}},{"from":{"id":"x1","port":"out"},"to":{"id":"x2","port":"in1"}},{"from":{"id":"cin","port":"out"},"to":{"id":"x2","port":"in2"}},{"from":{"id":"a","port":"out"},"to":{"id":"g","port":"in1"}},{"from":{"id":"b","port":"out"},"to":{"id":"g","port":"in2"}},{"from":{"id":"x1","port":"out"},"to":{"id":"p","port":"in1"}},{"from":{"id":"cin","port":"out"},"to":{"id":"p","port":"in2"}},{"from":{"id":"g","port":"out"},"to":{"id":"o","port":"in1"}},{"from":{"id":"p","port":"out"},"to":{"id":"o","port":"in2"}},{"from":{"id":"x2","port":"out"},"to":{"id":"s","port":"in"}},{"from":{"id":"o","port":"out"},"to":{"id":"cout","port":"in"}}]}}}
```

**Berechnen Sie $3 - 5$. Welches Bitmuster zeigt die Anzeige „binär“?**

[[1110]]
***************************************************************

$3 + \overline{0101} + 1 = 0011 + 1010 + 1 = 1110_2 = -2$. Ohne Vorzeichen gelesen steht dort 14, und $C = 0$: Es musste geborgt werden, denn ohne Vorzeichen ist $3 - 5$ nicht darstellbar. Der ATmega328P würde nach `sub` hier $C = 1$ (Borgen) melden.

***************************************************************

**Suchen Sie zwei Zahlen, bei deren Subtraktion $V = 1$ wird. Was gilt für die Vorzeichen von $A$ und $B$?**

[( )] $A$ und $B$ haben dasselbe Vorzeichen.
[(X)] $A$ und $B$ haben verschiedene Vorzeichen.
[( )] $V = 1$ tritt bei der Subtraktion nie auf.
***************************************************************

Zum Beispiel $7 - (-1) = 8$ oder $-8 - 1 = -9$, beides liegt außerhalb von $-8 … 7$. Die Subtraktion addiert $-B$; überlaufen kann eine Addition nur bei gleichen Vorzeichen von $A$ und $-B$, also bei verschiedenen Vorzeichen von $A$ und $B$.

***************************************************************

### Carry Look Ahead Addierer

    --{{0}}--
Beim Ripple-Carry-Addierer wartet jede Stufe auf die vorige. Der Carry-Look-Ahead-Addierer rechnet alle Überträge direkt aus den Eingängen aus und wartet auf niemanden.

Bei 64 Bit müsste der Übertrag durch 64 Stufen laufen. Der **Carry-Look-Ahead-Addierer** berechnet stattdessen alle Überträge $c_i$ parallel. Dazu zerlegt man die Übertragsgleichung:

$$
c_{i+1} = a_ib_i + (a_i \oplus b_i)\,c_i = G_i + P_i \cdot c_i
$$

+ „Generate“: $G_i = a_i \cdot b_i$ – Stelle $i$ **erzeugt** einen Übertrag, unabhängig von $c_i$.
+ „Propagate“: $P_i = a_i \oplus b_i$ – Stelle $i$ **reicht** einen ankommenden Übertrag weiter.

Für den Übertrag genügt auch $P_i = a_i + b_i$ (siehe Volladdierer). Mit $\oplus$ kann man $P_i$ zusätzlich für die Summe verwenden: $s_i = P_i \oplus c_i$.

Setzt man die Gleichungen ineinander ein, hängt jeder Übertrag nur noch von den $G_i$, $P_i$ und dem Eingangsübertrag $c_0$ ab:

$$
\begin{aligned}
c_1 &= G_0 + P_0c_0\\
c_2 &= G_1 + P_1G_0 + P_1P_0c_0\\
c_3 &= G_2 + P_2G_1 + P_2P_1G_0 + P_2P_1P_0c_0\\
c_4 &= G_3 + P_3G_2 + P_3P_2G_1 + P_3P_2P_1G_0 + P_3P_2P_1P_0c_0
\end{aligned}
$$

Lesen Sie $c_4$ so: Ein Übertrag kommt aus Stelle 3, wenn Stelle 3 ihn erzeugt, **oder** Stelle 2 ihn erzeugt und Stelle 3 ihn weiterreicht, **oder** …

Jede Gleichung ist eine DNF, also ein zweistufiges Schaltnetz. Mit einer Gatterlaufzeit $\tau$ liegen $G_i$ und $P_i$ nach $1\tau$ vor, alle Überträge nach $3\tau$ und alle Summenbits nach $4\tau$, unabhängig von $n$.

**Wie viele Eingänge hat das größte UND-Gatter in der Gleichung für $c_4$?**

[[5]]
***************************************************************

Der Term $P_3P_2P_1P_0c_0$ hat fünf Literale. Allgemein braucht $c_n$ ein UND mit $n + 1$ Eingängen und ein ODER mit $n + 1$ Eingängen. Für 64 Bit wären das Gatter mit 65 Eingängen.

***************************************************************

Der Preis: Die Gatter brauchen immer mehr Eingänge (hoher _Fan-in_), und $G_0$ und $P_0$ gehen in die Gleichungen aller höheren Überträge ein (hoher _Fan-out_). Die Zahl der UND-Gatter wächst quadratisch mit $n$: $c_k$ braucht $k$ UND-Gatter, für $c_1$ bis $c_n$ sind es zusammen $n(n+1)/2$. Reale Gatter mit vielen Eingängen sind langsam, deshalb baut man Carry-Look-Ahead-Addierer in Blöcken von etwa 4 Bit und verbindet die Blöcke wieder per Ripple oder über eine zweite Look-Ahead-Ebene. Der 74HC283 ist ein solcher 4-Bit-Block:

![Logikplan des 4-Bit-Addierers 74HC283 mit Carry-Look-Ahead](./images/09_Arithmetik/Carry_Look_Ahead_IC.png " Datenblatt 74HC283 [^2]")<!-- style="width: 100%; max-width: 800px;" -->

[^2]: Philips Semiconductors, Datenblatt 74HC283

<!-- data-type="none" -->
| Addierer           | Laufzeit (Gatterlaufzeiten) | Aufwand                        |
| ------------------ | --------------------------- | ------------------------------ |
| Ripple-Carry       | wächst linear mit $n$       | $n$ Volladdierer               |
| Carry-Look-Ahead   | konstant (idealisiert)      | UND-Gatter wachsen quadratisch mit $n$, größtes Gatter mit $n+1$ Eingängen |
| CLA in 4-Bit-Blöcken | wächst mit $n/4$          | Kompromiss, in der Praxis üblich |

### Carry Save Addierer

Sollen drei oder mehr Zahlen addiert werden, lohnt es sich, die Überträge zunächst gar nicht weiterzureichen. Ein **Carry-Save-Addierer** besteht aus $n$ Volladdierern ohne Kette: Jeder addiert in seiner Stelle die drei Bits der drei Zahlen und gibt Summe und Übertrag getrennt aus.

```
  10011 (a)                       19
+ 11001 (b)                       25
+ 01011 (c)                       11
-------                         ----
  00001 Summe ohne Überträge       1    je Stelle: XOR der drei Bits
 11011  Überträge                 54    je Stelle: Mehrheit, eine Stelle nach links (110110 = 54)
 ------                         ----
 110111 Gesamtsumme               55
```

Alle Stellen rechnen gleichzeitig, die Laufzeit ist die eines einzigen Volladdierers. Aus drei Zahlen sind zwei geworden. Erst diese beiden addiert ein gewöhnlicher Addierer, etwa ein Carry-Look-Ahead-Addierer.

Für nur zwei Summanden bringt das nichts. Bei vielen Summanden reduziert man jeweils drei Zahlen auf zwei, bis nur noch zwei übrig sind, und braucht nur am Ende einen einzigen Addierer mit Übertragskette.

## Exkurs: Multiplikation

> **Zum Nachlesen:** Dieser Exkurs zeigt, wie Hardware-Multiplizierer den Carry-Save-Addierer nutzen. In der Vorlesung reicht der Überblick über die drei Schritte am Ende; die Stufen im Einzelnen können Sie zu Hause nachvollziehen.

Schriftliches Multiplizieren im Dualsystem ist einfach: Jede Stelle von Faktor B ist 0 oder 1, das Teilprodukt ist also 0 oder Faktor A, um die Stelle verschoben.

```
     Faktor A   Faktor B   (211 x 206)
     11010011 x 11001110
(1)             00000000  0 x Faktor A
(2)            11010011   1 x Faktor A x 2
(3)           11010011    1 x Faktor A x 4
(4)          11010011
(5)         00000000
(6)        00000000
(7)       11010011
(8)      11010011
     -------------------
        1010100111001010   (43466)
```

Alle Teilprodukte entstehen gleichzeitig mit UND-Gattern, dafür braucht man $n^2$ Gatter. Bleibt die Frage, wie man die Teilprodukte (1) bis (8) schnell addiert.

Hier kommt der Carry-Save-Addierer zum Einsatz: Jeweils drei Teilprodukte werden zu Summe $S$ und Übertrag $C$ zusammengefasst und an die nächste Stufe gegeben. Die Reihenfolge ist wegen der Kommutativität der Addition frei; im Beispiel wurde eine übersichtliche Aufteilung gewählt. Ab Teilprodukt (4) ist die Verschiebung nicht mehr als Einrückung, sondern als angehängte Nullen geschrieben. Die Überträge $C$ sind bereits um eine Stelle nach links verschoben.

```
Stufe 1:

(1)        00000000           (4)     11010011000  <- Faktor A x 8, Verschiebung als angehängte Nullen
(2)       11010011            (5)    00000000
(3)      11010011             (6)   00000000
-------------------           -------------------
S1       1011101010           S2    0011010011000
C1       1000001000           C2    0000000000000

Stufe 2:
S1       1011101010           C2       0000000000
C1       1000001000           (7)  11010011000000
S2    0011010011000           (8) 110100110000000
---  --------------           -------------------
S3      11001111010           S4  101110101000000
C3    0010100010000           C4  100000100000000

Stufe 3:

S3      11001111010
C3    0010100010000
S4  101110101000000
-------------------
S5  101111000101010
C5  000101010100000

Stufe 4:

S5  101111000101010
C5  000101010100000
C4  100000100000000
-------------------
S6  001010110001010
C6 1001010001000000

Finale Aggregation

S6          001010110001010
C6       + 1001010001000000
        -------------------
Ergebnis:  1010100111001010 (43466)
```

+ Schritt 1: Teilprodukte mit UND-Gattern bilden
+ Schritt 2: Teilprodukte mit Carry-Save-Stufen auf zwei Zahlen reduzieren
+ Schritt 3: die letzten beiden Zahlen mit einem schnellen Addierer addieren

Das Produkt zweier $n$-Bit-Zahlen hat bis zu $2n$ Bit: $8 \times 8$ Bit ergeben 16 Bit.

## Und im ATmega328P?

    --{{0}}--
Der ATmega328P auf dem Arduino Uno hat ein 8-Bit-Rechenwerk. Wir sehen uns an, wie er damit größere Zahlen addiert, wo er Carry und Overflow ablegt und was mit Kommazahlen passiert.

**16-Bit-Addition mit 8-Bit-Befehlen**

Ein `int` ist auf dem ATmega328P 16 Bit breit, das Rechenwerk aber nur 8 Bit. Der Compiler übersetzt

```c
int16_t summe(int16_t a, int16_t b) {
  return a + b;
}
```

in zwei Befehle (avr-gcc, `-Os`):

```asm
add r24, r22      ; untere Bytes:  r24 = r24 + r22,      Übertrag ins Carry-Flag
adc r25, r23      ; obere Bytes:   r25 = r25 + r23 + C   ("add with carry")
```

`add r24, r22` ist der Befehl, dessen Bitmuster `0x0F86` wir in VL 08 zerlegt haben. `adc` addiert zusätzlich das Carry-Flag: Es übernimmt die Rolle von $c_8$ zwischen den beiden Bytes, wie der Übertrag zwischen zwei Volladdierern. Für die Subtraktion gibt es entsprechend `sub` und `sbc` (subtract with carry), und `neg` bildet das Zweierkomplement eines Registers in einem Befehl.

**Wie viele Befehle braucht der ATmega328P, um zwei 32-Bit-Zahlen (`long`) zu addieren?**

[[4]]
***************************************************************

Ein `add` für die untersten Bytes und drei `adc` für die übrigen drei Bytes. Das ist die Ripple-Idee über Bytes statt über Bits.

***************************************************************

**Das Statusregister `SREG`**

Nach jeder Rechnung legt das Rechenwerk Informationen über das Ergebnis im Statusregister ab:

<!-- data-type="none" -->
| Bit | Name | Bedeutung                                                      |
| --- | ---- | -------------------------------------------------------------- |
| C   | Carry | Übertrag aus Bit 7 (bei Subtraktion: Borgen)                   |
| Z   | Zero  | Ergebnis ist 0                                                 |
| N   | Negative | Bit 7 des Ergebnisses, das Vorzeichen im Zweierkomplement   |
| V   | Overflow | Überlauf im Zweierkomplement                                |
| S   | Sign  | $N \oplus V$, das richtige Vorzeichen auch nach einem Überlauf |
| H   | Half Carry | Übertrag aus Bit 3                                        |

Bedingte Sprünge werten diese Bits aus: `brcs` springt bei $C = 1$, `brvs` bei $V = 1$, `brlt` („kleiner als“ für Zahlen mit Vorzeichen) bei $S = 1$. Wie das Rechenwerk die Flags erzeugt, sehen wir in VL 10.

**Überlauf in C**

In C entscheidet der Datentyp, ob ein Bitmuster mit oder ohne Vorzeichen gelesen wird: `int8_t` reicht von $-128$ bis $127$, `uint8_t` von $0$ bis $255$. C prüft keinen Überlauf: Passt ein Ergebnis nicht in den Typ, wird es beim Speichern einfach auf die Bitbreite abgeschnitten.

```cpp       ueberlauf.ino
void setup() {
  Serial.begin(9600);

  int8_t  a = 120, b = 10;     // mit Vorzeichen: -128 ... 127
  int8_t  s = a + b;

  uint8_t u = 200, v = 100;    // ohne Vorzeichen: 0 ... 255
  uint8_t w = u + v;

  Serial.println(s);
  Serial.println(w);
}

void loop() {}
```
@AVR8js.sketch

**Welchen Wert gibt der Sketch für `s` aus?**

[[-126]]
***************************************************************

$120 + 10 = 130$. C rechnet intern mit `int` (16 Bit), dort passt 130 noch. Erst beim Speichern in die 8-Bit-Variable wird abgeschnitten: $1000\,0010_2$, als `int8_t` gelesen $-128 + 2 = -126$. Für `w`: $300 - 256 = 44$. Ein Flag sieht das Programm dabei nie. Weil alle Werte schon feststehen, rechnet der Compiler beide Ergebnisse sogar beim Übersetzen aus (`ldi r24, -126`); zur Laufzeit wird gar nicht addiert. Wer einen Überlauf erkennen will, muss selbst prüfen, etwa indem er in einem größeren Typ rechnet und das Ergebnis mit den Grenzen vergleicht.

***************************************************************

**Rechnen ohne Gleitkomma-Hardware**

Der ATmega328P hat einen Hardware-Multiplizierer (`mul`, 8 × 8 Bit → 16 Bit in zwei Takten), aber kein Rechenwerk für Division und keines für Gleitkommazahlen. Aus `a + b` mit zwei `float`-Variablen macht der Compiler einen Aufruf einer Bibliotheksfunktion:

```asm
call __addsf3     ; float-Addition als Unterprogramm aus vielen 8-Bit-Befehlen
```

Der Sketch misst, wie lange tausend Additionen mit `int` und mit `float` dauern. `volatile` verhindert, dass der Compiler die Schleifen wegoptimiert.

```cpp       float_zeit.ino
volatile int   i1 = 1234,  i2 = 5678,  iErg;
volatile float f1 = 12.34, f2 = 56.78, fErg;

void setup() {
  Serial.begin(9600);
  unsigned long t0 = micros();
  for (int k = 0; k < 1000; k++) iErg = i1 + i2;
  unsigned long t1 = micros();
  for (int k = 0; k < 1000; k++) fErg = f1 + f2;
  unsigned long t2 = micros();

  Serial.print("1000 int-Additionen:   ");
  Serial.print(t1 - t0);
  Serial.println(" us");
  Serial.print("1000 float-Additionen: ");
  Serial.print(t2 - t1);
  Serial.println(" us");
}

void loop() {}
```
@AVR8js.sketch

**Etwa wievielmal so lange dauern die `float`-Additionen in der Messung wie die `int`-Additionen?**

[( )] gleich lang
[( )] etwa doppelt so lange
[(X)] etwa acht- bis zehnmal so lange
[( )] etwa tausendmal so lange
***************************************************************

Im Simulator ergeben sich etwa 1130 µs gegen 9300 µs. Beide Zeiten enthalten die Schleife und das Laden und Speichern der Variablen. Ein `int`-Durchlauf dauert gut 1 µs, also etwa 18 Takte bei 16 MHz; die Addition selbst sind davon nur zwei Befehle (`add`, `adc`). Ein `float`-Durchlauf dauert über 9 µs, etwa 150 Takte. Zieht man den Rahmen ab (Schleife, vier Byte je Operand laden, Aufruf, Ergebnis speichern: einige Dutzend Takte), bleiben für `__addsf3` allein rund 100 Takte, ein Vielfaches der zwei Takte für `add` und `adc`. Die Funktion vergleicht die Exponenten, verschiebt eine Mantisse, addiert und normalisiert das Ergebnis, alles mit 8-Bit-Befehlen. Controller mit Gleitkomma-Rechenwerk (FPU) für 32 Bit, etwa ein Cortex-M4F, erledigen eine `float`-Addition in einem Takt; `double` rechnen auch sie in Software. Auf dem ATmega328P ist `double` mit avr-gcc übrigens ebenfalls nur 32 Bit breit.

Auf dem ATmega328P rechnet man deshalb gern mit ganzen Zahlen in kleineren Einheiten, zum Beispiel in Millivolt statt in Volt.

***************************************************************

## Was Sie heute mitnehmen

    --{{0}}--
Diese Punkte fassen die Vorlesung zusammen, von der Darstellung einer Zahl bis zu den Schaltnetzen, die zwei Zahlen addieren. Das Addier-/Subtrahierwerk ist der Kern des Rechenwerks, das wir in der nächsten Vorlesung um logische Operationen erweitern.

+ **Stellenwertsysteme:** Der Wert einer Ziffer hängt von ihrer Position ab; mit $n$ Stellen zur Basis $b$ stellen Sie die Zahlen $0$ bis $b^n-1$ dar. Zwischen Dual, Oktal und Hexadezimal rechnen Sie blockweise um. Nicht jede Dezimalzahl hat eine endliche Dualdarstellung, $0{,}1$ zum Beispiel nicht; Gleitkommazahlen speichern deshalb oft nur eine Näherung.
+ **Zweierkomplement:** Negieren durch Invertieren und Addition von 1; das höchste Bit hat das Gewicht $-2^{n-1}$. Es gibt nur eine Null, Addition und Subtraktion laufen über dasselbe Rechenwerk, der Bereich $-2^{n-1} … 2^{n-1}-1$ ist asymmetrisch.
+ **Carry und Overflow:** Bei fester Wortbreite kann eine Summe nicht mehr hineinpassen. $C$ meldet das für Zahlen ohne Vorzeichen, $V = c_n \oplus c_{n-1}$ für Zahlen im Zweierkomplement. Das Rechenwerk ist dasselbe, nur die Lesart unterscheidet sich.
+ **Halb- und Volladdierer:** Der Halbaddierer liefert $S = A \oplus B$ und $C = AB$; der Volladdierer addiert zusätzlich den Übertrag der vorigen Stelle, sein Übertrag ist die Mehrheitsfunktion.
+ **Addierwerke:** $n$ verkettete Volladdierer bilden den Ripple-Carry-Addierer, dessen Laufzeit mit $n$ wächst. Mit XOR-Gattern vor $B$ und $SUB$ am Übertragseingang wird daraus ein Addier-/Subtrahierwerk.
+ **Carry-Look-Ahead:** Aus Generate $G_i$ und Propagate $P_i$ werden alle Überträge parallel berechnet. Wegen Fan-in und Fan-out baut man ihn in Blöcken. Für viele Summanden, etwa bei der Multiplikation, fasst der Carry-Save-Addierer drei Zahlen ohne Übertragskette zu zwei zusammen.
+ **Im ATmega328P:** Das 8-Bit-Rechenwerk addiert 16-Bit-Zahlen mit `add` und `adc`, die Flags $C$, $V$, $N$, $Z$ stehen im Statusregister `SREG`. Gleitkommarechnungen laufen in Software und sind deutlich langsamer als Ganzzahlrechnungen.

**Prüfen Sie sich:**

+ Was unterscheidet ein Stellenwertsystem von einer additiven Zahlschrift wie den römischen Zahlen?
+ Warum lassen sich Dual-, Oktal- und Hexadezimalzahlen blockweise ineinander umrechnen, Dezimalzahlen aber nicht?
+ Wandeln Sie $0{,}1_{10}$ in eine Dualzahl um. Was folgt daraus für einen Vergleich `if (x == 0.3)` in C?
+ Welche Nachteile haben Betrag und Vorzeichen und das Einerkomplement, und warum arbeiten Rechner mit dem Zweierkomplement?
+ Welchen Zahlenbereich decken 8 Bit im Zweierkomplement ab, und warum gibt es $-128$, aber nicht $+128$?
+ Woran erkennen Sie bei einer Addition einen Überlauf für Zahlen ohne Vorzeichen, und woran für Zahlen im Zweierkomplement?
+ Stellen Sie Wahrheitstafel und Gleichungen eines Halb- und eines Volladdierers auf. Wie erweitern Sie ein 4-Bit-Addierwerk zu einem Addier-/Subtrahierwerk?
+ Welchen Vorteil bringt der Carry-Look-Ahead-Addierer gegenüber dem Ripple-Carry-Addierer, und warum setzt man ihn in Blöcken um?
+ Warum braucht der ATmega328P für eine 16-Bit-Addition zwei Befehle, und welche Rolle spielt dabei das Carry-Flag?

## Hausaufgaben

Die Übung am 14. bzw. 17.12. behandelt Rechnerarithmetik und den Weg zur CPU (VL 09 und 10). Teil A prüfen Sie direkt hier, Teil B bringen Sie in die Übung mit (Blatt 3, Aufgaben 3 und 4).

**Teil A – mit Selbstkontrolle**

**Aufgabe 1: Hexadezimal lesen**

In Datenblättern und in der Hex-Datei aus VL 00 stehen Zahlen hexadezimal. **Welchen Dezimalwert hat `0xB7`?**

[[183]]
***************************************************************

$B7_{16} = 11 \cdot 16 + 7 = 183$, dual $1011\,0111_2$ (je Hexadezimalziffer vier Bit).

***************************************************************

**Aufgabe 2: Zweierkomplement lesen**

**Welchen Wert hat das 8-Bit-Muster $1110\,0111_2$ im Zweierkomplement?**

[[-25]]
***************************************************************

Mit dem Gewicht des höchsten Bits: $-128 + 64 + 32 + 4 + 2 + 1 = -25$. Oder: invertieren $0001\,1000_2$, plus 1 ergibt $0001\,1001_2 = 25$, also $-25$.

***************************************************************

**Aufgabe 3: Carry und Overflow**

**Sie addieren mit 4 Bit $1010 + 1100$. Welche Aussage stimmt?**

[( )] Das Ergebnis $0110$ ist ohne und mit Vorzeichen richtig.
[( )] $C = 1$, $V = 0$: nur ohne Vorzeichen falsch.
[(X)] $C = 1$, $V = 1$: ohne und mit Vorzeichen falsch.
[( )] $C = 0$, $V = 1$: nur mit Vorzeichen falsch.
***************************************************************

$1010 + 1100 = (1)0110$. Ohne Vorzeichen: $10 + 12 = 22 > 15$, $C = 1$. Mit Vorzeichen: $-6 + (-4) = -10 < -8$, das Ergebnis $0110 = 6$ ist positiv, $V = 1$. In die höchste Stelle läuft kein Übertrag ($c_3 = 0$), aus ihr heraus einer ($c_4 = 1$): $V = 1 \oplus 0 = 1$.

***************************************************************

**Aufgabe 4: 2-Bit-Multiplizierer**

Ein Multiplizierer für zwei 2-Bit-Zahlen ohne Vorzeichen soll jedes Produkt exakt ausgeben. **Wie viele Bit braucht der Ausgang mindestens?**

[[4]]
***************************************************************

Das größte Produkt ist $3 \cdot 3 = 9 = 1001_2$, also 4 Bit. Allgemein hat das Produkt zweier $n$-Bit-Zahlen bis zu $2n$ Bit. Wer mag, baut den Multiplizierer in DigiSim aus vier UND-Gattern für die Teilprodukte und zwei Halbaddierern.

***************************************************************

**Teil B – für die Übung**

**Aufgabe 5: Zweierkomplement, Carry und Overflow (Blatt 3, Aufgabe 3)**

Rechnen Sie mit 8 Bit im Zweierkomplement.

1. Stellen Sie $100$, $-100$, $50$, $-50$, $-1$ und $-128$ dar. Welcher Zahlenbereich ist darstellbar? Warum gibt es $-128$, aber nicht $+128$?
2. Berechnen Sie binär $100 + 50$, $(-100) + (-50)$, $100 + (-50)$ und $(-100) + 50$. Geben Sie jeweils das 8-Bit-Ergebnis, den Übertrag $C$ aus der höchsten Stelle und das Overflow-Bit $V$ an.
3. Interpretieren Sie dieselben Bitmuster als vorzeichenlose Zahlen (0–255). Wann ist $C$, wann $V$ das richtige Fehlersignal?

**Aufgabe 6: Addierwerke (Blatt 3, Aufgabe 4)**

1. Stellen Sie die Wahrheitstafel eines Volladdierers mit den Eingängen $a_i$, $b_i$, $c_i$ auf und leiten Sie $s_i$ und $c_{i+1}$ her. Woher kennen Sie die Funktion $c_{i+1}$ schon?
2. Vier Volladdierer bilden einen Ripple-Carry-Addierer. Jedes Gatter braucht eine Laufzeit $\tau$. Nach wie vielen $\tau$ liegt $c_4$ sicher an, wenn alle Eingänge gleichzeitig anliegen? Wie wächst die Zeit mit der Wortbreite?
3. Erweitern Sie den 4-Bit-Addierer mit einem Steuereingang $SUB$ zu einem Addier-/Subtrahierwerk. Welche Bausteine brauchen Sie, und wohin geht $SUB$?
4. Beim Carry-Look-Ahead-Addierer ist $G_i = a_ib_i$ und $P_i = a_i \oplus b_i$. Schreiben Sie $c_2$ und $c_3$ nur mit $G$, $P$ und $c_0$. Warum ist das schneller, und warum baut man trotzdem keinen 64-Bit-CLA am Stück?

## Nächste Vorlesung

Am **Donnerstag, 10.12.**, wird aus dem Addierwerk ein Prozessor: Wir erweitern es um logische Operationen und einen Multiplexer, der über einen Steuercode die Operation auswählt – das ist die ALU. Mit Registern, Programmzähler und Steuerwerk entsteht daraus Schritt für Schritt die Von-Neumann-Architektur. Die Flags $C$ und $V$ von heute begegnen uns dort als Statusbits wieder.

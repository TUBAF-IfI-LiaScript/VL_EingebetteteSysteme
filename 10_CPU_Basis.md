<!--

author:   Sebastian Zug & André Dietrich & Fabian Bär & Copilot & Claude Code (Opus 5.5)
email:    sebastian.zug@informatik.tu-freiberg.de & andre.dietrich@informatik.tu-freiberg.de & fabian.baer@student.tu-freiberg.de
version:  0.1.3
language: de
narrator: Deutsch Female

import:   https://raw.githubusercontent.com/liascript-templates/plantUML/master/README.md
          https://raw.githubusercontent.com/LiaTemplates/DigiSim/master/README.md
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

[![LiaScript](https://raw.githubusercontent.com/LiaScript/LiaScript/master/badges/course.svg)](https://liascript.github.io/course/?https://raw.githubusercontent.com/TUBAF-IfI-LiaScript/VL_EingebetteteSysteme/master/10_CPU_Basis.md#1)

# Von mathematischen Operationen zur CPU

| Parameter                | Kursinformationen                                                                                        |
| ------------------------ | -------------------------------------------------------------------------------------------------------- |
| **Veranstaltung:**       | @config.lecture                                                                                          |
| **Semester:**            | @config.semester                                                                                         |
| **Hochschule:**          | `Technische Universität Freiberg`                                                                        |
| **Inhalte:**             | `ALU und Statusbits, Steuerwerk und Programmzähler, Befehlszyklus, Von-Neumann-Architektur`              |
| **Link auf GitHub:**     | https://github.com/TUBAF-IfI-LiaScript/VL_EingebetteteSysteme/blob/master/10_CPU_Basis.md              |
| **Autoren:**             | @author                                                                                                  |

![](https://media.giphy.com/media/10PNyg7YOcaBQA/giphy-downsized.gif)

---------------------------------------------------------------------

**Lernziele:** Nach dieser Vorlesung können Sie

+ beschreiben, welche Operationen eine ALU bereitstellt, wie Funktionsbits die Operation und ein weiteres Bit das Zielregister auswählen und welche Statusbits die ALU liefert,
+ erklären, wie aus einer ALU mit Speicher und Steuerwerk Schritt für Schritt ein programmierbarer Rechner entsteht,
+ die Aufgaben des Steuerwerks und die Rolle des Programmzählers im Befehlszyklus aus Holen, Dekodieren und Ausführen erläutern und begründen, warum ein Ladebefehl mehr Speicherzugriffe braucht als eine ALU-Operation,
+ die Bausteine und Prinzipien der Von-Neumann-Architektur benennen, ihren Engpass erklären und sie von der Harvard-Architektur des ATmega328P abgrenzen,
+ erklären, was Memory-Mapped I/O bedeutet, und es am Port B des ATmega328P zeigen.

<!-- kurslandkarte:knopf-start -->

<a href="https://tubaf-ifi-liascript.github.io/VL_EingebetteteSysteme/kurslandkarte/#termin=10" style="display: inline-block; padding: 0.5em 1.1em; background-color: #00718A; color: #ffffff; text-decoration: none; font-family: 'IBM Plex Sans', 'Segoe UI', system-ui, sans-serif; font-weight: 600;">🗺️ Diese Vorlesung in der Kurslandkarte →</a>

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

           +----------------------------+  -.      ╔═══════════════╗
  Ebene 2  | Mikroarchitektur           |   |   ◀══║ HIER SIND WIR!║
           +----------------------------+   |      ╚═══════════════╝
                                            ⎬ Automaten, Speicher, Logik
           +----------------------------+   |
  Ebene 1  | Digitale Logik             |   |
           +----------------------------+  -.

           +----------------------------+
  Ebene 0  | E-Technik, Physik          |     Analoge Phänomene
           +----------------------------+                                      .
```

---------------------------------------------------------------------

## Ausgangspunkt

    --{{0}}--
Wir haben in den letzten Wochen Zähler, Register, Schieberegister und Addierer gebaut. Heute setzen wir sie zu einem programmierbaren Rechner zusammen – auf der Ebene von Blockschaltbildern. Wie die einzelnen Blöcke im Detail aussehen, sehen wir uns in der nächsten Vorlesung am Modellrechner an.

> **Aufgabe:** Welche Funktion haben die folgenden Schaltwerke und Schaltnetze? Und wofür könnte ein Rechner sie brauchen?

**Schaltung 1**

![](./images/10_CPU_Basis/Zaehler.png)<!-- style="width: 50%; max-width: 800px;" -->

**Schaltung 2**

![](./images/10_CPU_Basis/ShiftRegister.png "[^Alnoaman]")<!-- style="width: 70%; max-width: 800px;" -->

**Schaltung 3**

![](./images/09_Arithmetik/Full_Adder.svg.png)<!-- style="width: 35%; max-width: 600px;" -->

[^Alnoaman]: Ali Alnoaman, Foreneintrag Electrical Engineering, [Link](https://electronics.stackexchange.com/questions/443939/need-a-simple-explanation-of-a-left-right-shift-register)

**Welche der drei Schaltungen eignet sich, um festzuhalten, an welcher Stelle eines Programms der Rechner gerade steht?**

[(X)] Schaltung 1
[( )] Schaltung 2
[( )] Schaltung 3
***************************************************************

Schaltung 1 ist ein synchroner 3-Bit-Zähler aus D-Flip-Flops (VL 08): Mit jedem Takt zählt er um eins weiter. Genau das braucht ein Rechner, der Befehle nacheinander abarbeitet – im Rechner heißt dieser Zähler **Programmzähler**.

Schaltung 2 ist ein 4-Bit-Schieberegister (PIPO, links und rechts): ein Register, das Werte speichert und verschieben kann. Schaltung 3 ist der Volladdierer aus VL 09, der Kern des Rechenwerks.

***************************************************************

Damit haben wir die Zutaten beisammen:

| Schaltung                  | aus VL | Rolle im Rechner                                     |
| -------------------------- | ------ | ---------------------------------------------------- |
| Zähler                     | 08     | Programmzähler: zeigt auf den nächsten Befehl        |
| Register, Schieberegister  | 08     | Datenregister A und B, Schieben als Operation        |
| Volladdierer, Addierwerk   | 09     | Rechenwerk (ALU)                                     |
| Multiplexer, Dekodierer    | 05     | Auswahl einer Operation, Auswahl einer Speicherzelle |

In vier Schritten bauen wir daraus einen Rechner. Jeder Schritt erfüllt einen Wunsch, den der vorige offen lässt.

## Schritt 1 - Operationsauswahl

    --{{0}}--
Unser Addierwerk aus der letzten Vorlesung kann genau eine Operation. Ein Rechner soll aber zwischen vielen Operationen wählen können. Der erste Schritt ist deshalb eine Einheit, die mehrere Operationen enthält und über einen Code auswählt, welche gerade gilt.

Zwischenstand

| Stufe | Funktionalität                                                       | Wunschzettel                                                     |
|-------|----------------------------------------------------------------------|------------------------------------------------------------------|
| 0     | Addition/Subtraktion von einzelnen Werten $\color{green} \mathbf{✓}$ |                                                                  |
| 1     |                                                                      | Flexibles Handling mehrerer Operationen $\color{red} \mathbf{?}$ |

Typische Operationen einer ALU (Arithmetic Logic Unit, Rechenwerk):

+ Logische Funktionen: OR, AND, EXOR, NOT
+ Arithmetische Funktionen: ADD, SUB, MUL, DIV
+ Schieben: nach links oder rechts (logisch oder arithmetisch)

Unsere Beispiel-ALU enthält acht davon, NOT und das Rechtsschieben fehlen. Die drei Funktionsbits $F_0F_1F_2$ wählen die Operation, das Bit $Z$ das Zielregister.

![](./images/10_CPU_Basis/ALU.png)<!-- style="width: 80%; max-width: 600px;" -->

| $F_0F_1F_2$ | 000 | 001 | 010  | 011 | 100 | 101 | 110 | 111 |
| ----------- | --- | --- | ---- | --- | --- | --- | --- | --- |
| Operation   | OR  | AND | EXOR | ADD | SUB | MUL | DIV | SL  |

Beide Register A und B liegen an allen acht Funktionseinheiten. Die Funktionsbits entscheiden, welche Einheit rechnet und welches Ergebnis durchkommt, mit Multiplexer bzw. Demultiplexer wie in VL 05. Das Bit $Z$ legt fest, wohin das Ergebnis geschrieben wird: $Z = 0$ nach Register A, $Z = 1$ nach Register B.

Der **Status** $S$ fasst Besonderheiten des Ergebnisses als einzelne Bits zusammen, die sogenannten Flags:

| Flag             | gesetzt, wenn …                                                | bekannt aus |
| ---------------- | -------------------------------------------------------------- | ----------- |
| Übertrag $C$     | ein Übertrag aus der höchsten Stelle entsteht (ohne Vorzeichen) | VL 09       |
| Überlauf $V$     | das Ergebnis im Zweierkomplement nicht darstellbar ist         | VL 09       |
| Null (Zero)      | alle Bits des Ergebnisses 0 sind                               | neu         |
| Negativ          | das höchste Bit des Ergebnisses 1 ist                          | neu         |
| Fehler           | z. B. durch null geteilt wurde                                 | neu         |

Die Flags braucht später das Steuerwerk: Daran entscheidet es, ob ein Programm zum Beispiel eine Schleife wiederholt oder verlässt.

**Befehle statt Steuerbits**

Wie „programmieren“ wir dieses System? Jede Kombination aus Funktionsbits und Zielregister bekommt einen Namen. Das 4-Bit-Muster $F_0F_1F_2Z$ ist damit ein **Befehlswort**: 8 Operationen × 2 Zielregister = 16 Befehle.

<!-- data-type="none" -->
| Operation | $F_0F_1F_2$ | Ergebnis nach A ($Z = 0$) | Ergebnis nach B ($Z = 1$) |
| --------- | ----------- | ------------------------- | ------------------------- |
| OR        | 000         | `OR_A` = 0000             | `OR_B` = 0001             |
| AND       | 001         | `AND_A` = 0010            | `AND_B` = 0011            |
| EXOR      | 010         | `EOR_A` = 0100            | `EOR_B` = 0101            |
| ADD       | 011         | `ADD_A` = 0110            | `ADD_B` = 0111            |
| SUB       | 100         | `SUB_A` = 1000            | `SUB_B` = 1001            |
| MUL       | 101         | `MUL_A` = 1010            | `MUL_B` = 1011            |
| DIV       | 110         | `DIV_A` = 1100            | `DIV_B` = 1101            |
| SL        | 111         | `SL_A` = 1110             | `SL_B` = 1111             |

Diese Codierung gilt nur für unsere Beispiel-ALU. Wie die Befehlsworte eines konkreten Rechners aussehen, legen wir in VL 11 für den Modellrechner fest.

Beispielanwendungen: Wir wiederholen denselben Befehl dreimal und beobachten Register B.

|              | Inkrementieren          | Togglen                 |
|--------------|-------------------------|-------------------------|
| Vorbereitung | A ← 1, B ← 0            | A ← 1, B ← 0            |
| "Programm"   | `ADD_B` (0111): B = 1   | `EOR_B` (0101): B = 1   |
|              | `ADD_B` (0111): B = 2   | `EOR_B` (0101): B = 0   |
|              | `ADD_B` (0111): B = 3   | `EOR_B` (0101): B = 1   |

**Welches Befehlswort berechnet $A - B$ und legt das Ergebnis in Register B ab?**

[[1001]]
***************************************************************

SUB hat die Funktionsbits 100, Zielregister B heißt $Z = 1$: `SUB_B` = 1001.

***************************************************************

**A = 0101, B = 0011. Welches Bitmuster steht nach `EOR_A` in Register A?**

[[0110]]
***************************************************************

$0101 \oplus 0011 = 0110$. EXOR setzt ein Bit genau dort, wo sich A und B unterscheiden. Register B bleibt unverändert, weil $Z = 0$ das Ergebnis nach A schreibt.

***************************************************************

### Die ALU in der Simulation

Die Simulation enthält die ersten vier Operationen der Beispiel-ALU, also $F_0 = 0$. Die beiden Bits $F_1F_2$ wählen über einen 4-zu-1-Multiplexer (VL 05), welches Ergebnis durchkommt; der Addierer ist der Baustein aus VL 09. Die Lampen zeigen drei Flags: $C$ (nur bei ADD), Null und Negativ. Das Zielregister lassen wir weg, das Ergebnis erscheint in der Anzeige. Zahlen eintragen und mit Enter bestätigen.

```json @DigiSim.evalJson
{"router":"manhattan","devices":{"A":{"type":"NumEntry","label":"A","bits":4,"numbase":"dec","propagation":0,"position":{"x":0,"y":40}},"B":{"type":"NumEntry","label":"B","bits":4,"numbase":"dec","propagation":0,"position":{"x":0,"y":240}},"F":{"type":"NumEntry","label":"F1 F2","bits":2,"numbase":"bin","propagation":0,"position":{"x":0,"y":440}},"or4":{"type":"Or","label":"OR","bits":4,"propagation":0,"position":{"x":120,"y":0}},"and4":{"type":"And","label":"AND","bits":4,"propagation":0,"position":{"x":120,"y":100}},"xor4":{"type":"Xor","label":"EXOR","bits":4,"propagation":0,"position":{"x":120,"y":200}},"add":{"type":"Addition","label":"ADD","bits":{"in1":4,"in2":4,"out":5},"propagation":0,"position":{"x":120,"y":310}},"summe":{"type":"BusSlice","slice":{"first":0,"count":4,"total":5},"propagation":0,"position":{"x":220,"y":290}},"carry":{"type":"BusSlice","slice":{"first":4,"count":1,"total":5},"propagation":0,"position":{"x":220,"y":360}},"mux":{"type":"Mux","label":"Auswahl","bits":{"in":4,"sel":2},"propagation":0,"position":{"x":320,"y":140}},"erg":{"type":"NumDisplay","label":"Ergebnis","bits":4,"numbase":"dec","propagation":0,"position":{"x":450,"y":100}},"ergb":{"type":"NumDisplay","label":"binär","bits":4,"numbase":"bin","propagation":0,"position":{"x":450,"y":170}},"istadd":{"type":"AndReduce","bits":2,"propagation":0,"position":{"x":220,"y":440}},"cflag":{"type":"And","propagation":0,"position":{"x":320,"y":400}},"C":{"type":"Lamp","label":"C","propagation":0,"position":{"x":450,"y":400}},"null":{"type":"NorReduce","bits":4,"propagation":0,"position":{"x":420,"y":260}},"Z0":{"type":"Lamp","label":"Null","propagation":0,"position":{"x":520,"y":260}},"msb":{"type":"BusSlice","slice":{"first":3,"count":1,"total":4},"propagation":0,"position":{"x":420,"y":330}},"N":{"type":"Lamp","label":"Negativ","propagation":0,"position":{"x":520,"y":330}}},"connectors":[{"from":{"id":"A","port":"out"},"to":{"id":"or4","port":"in1"}},{"from":{"id":"B","port":"out"},"to":{"id":"or4","port":"in2"}},{"from":{"id":"A","port":"out"},"to":{"id":"and4","port":"in1"}},{"from":{"id":"B","port":"out"},"to":{"id":"and4","port":"in2"}},{"from":{"id":"A","port":"out"},"to":{"id":"xor4","port":"in1"}},{"from":{"id":"B","port":"out"},"to":{"id":"xor4","port":"in2"}},{"from":{"id":"A","port":"out"},"to":{"id":"add","port":"in1"}},{"from":{"id":"B","port":"out"},"to":{"id":"add","port":"in2"}},{"from":{"id":"add","port":"out"},"to":{"id":"summe","port":"in"}},{"from":{"id":"add","port":"out"},"to":{"id":"carry","port":"in"}},{"from":{"id":"or4","port":"out"},"to":{"id":"mux","port":"in0"}},{"from":{"id":"and4","port":"out"},"to":{"id":"mux","port":"in1"}},{"from":{"id":"xor4","port":"out"},"to":{"id":"mux","port":"in2"}},{"from":{"id":"summe","port":"out"},"to":{"id":"mux","port":"in3"}},{"from":{"id":"F","port":"out"},"to":{"id":"mux","port":"sel"}},{"from":{"id":"mux","port":"out"},"to":{"id":"erg","port":"in"}},{"from":{"id":"mux","port":"out"},"to":{"id":"ergb","port":"in"}},{"from":{"id":"F","port":"out"},"to":{"id":"istadd","port":"in"}},{"from":{"id":"istadd","port":"out"},"to":{"id":"cflag","port":"in1"}},{"from":{"id":"carry","port":"out"},"to":{"id":"cflag","port":"in2"}},{"from":{"id":"cflag","port":"out"},"to":{"id":"C","port":"in"}},{"from":{"id":"mux","port":"out"},"to":{"id":"null","port":"in"}},{"from":{"id":"null","port":"out"},"to":{"id":"Z0","port":"in"}},{"from":{"id":"mux","port":"out"},"to":{"id":"msb","port":"in"}},{"from":{"id":"msb","port":"out"},"to":{"id":"N","port":"in"}}]}
```

**Stellen Sie A = 7 und B = 9 ein und wählen Sie ADD ($F_1F_2$ = 11). Was zeigt die ALU?**

[( )] Ergebnis 16, keine Lampe leuchtet
[( )] Ergebnis 0, nur die Lampe Null leuchtet
[(X)] Ergebnis 0, die Lampen $C$ und Null leuchten
[( )] Ergebnis 15, die Lampe Negativ leuchtet
***************************************************************

$7 + 9 = 16 = 1\,0000_2$. Das Ergebnis hat nur vier Bit, die führende 1 geht als Übertrag $C$ heraus. Übrig bleibt $0000$: Das Null-Flag ist gesetzt, obwohl die Summe nicht null ist. Erst beide Flags zusammen zeigen, was passiert ist.

***************************************************************

**Unsere ALU hat kein NOT. Welchen Wert (dezimal) müssen Sie bei B eintragen, damit EXOR ($F_1F_2$ = 10) alle Bits von A invertiert?**

[[15]]
***************************************************************

$x \oplus 1 = \overline{x}$ und $x \oplus 0 = x$. Mit $B = 1111_2 = 15$ wird jedes Bit von A umgedreht. Eine eigene NOT-Einheit ist also verzichtbar – ein Grund, warum unsere ALU mit acht Operationen auskommt.

***************************************************************

> [!TIP] Ausprobieren
> Welche Lampe leuchtet bei A = 12, B = 3 und AND? Warum leuchtet $C$ bei OR nie, auch wenn A + B größer als 15 wäre?

## Schritt 2 - Sequenz von Berechnungen

    --{{0}}--
Bisher stellen wir die Steuerbits von Hand ein, Befehl für Befehl. Jetzt soll die Maschine eine ganze Folge von Befehlen selbst abarbeiten. Dazu brauchen wir einen Speicher für die Befehle und eine Einheit, die sie der Reihe nach holt.

Zwischenstand

| Stufe | Funktionalität                                                                                             | Wunschzettel                                                                                                                                                                                         |
|-------|------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 0     | Addition/Subtraktion von einzelnen Werten $\color{green} \mathbf{✓}$                                       |                                                                                                                                                                                                      |
| 1     | Arithmetische Einheit mit mehreren Funktionen und wählbarem Ergebnisregister      $\color{green} \mathbf{✓}$ |                                                                                                                                                                                                      |
| 2     |                                                                                                            | Sequenz von Berechnungsfolgen  $\color{red} \mathbf{?}$ $$\begin{aligned} & Reg\_A \leftarrow 3 \\ & Reg\_B \leftarrow 2 \\ & ADD\_B \\ & Reg\_A \leftarrow -3 \\ & MUL\_B  \\ & ... \end{aligned}$$ |

Für diesen Schritt fassen wir das Schaltbild unserer ALU mit 8 Funktionen in einem abstrakteren Schaubild zusammen.

```text @plantUML.png
@startditaa
           +-----+-----+
           |  A  |  B  |
    Daten  +-----+-----+
<--------->+cFF4       |
           |           |
 Kontrolle |    ALU    |
---------->+           |
           |           |
   Status  |           |
<----------+           |
           +-----------+
@endditaa
```

| Bezeichnung | Bedeutung                                         |
|-------------|---------------------------------------------------|
| A, B        | Datenregister                                     |
| Daten       | Zugriff auf die Datenregister                     |
| Kontrolle   | Funktionsbits $F_0$ bis $F_2$ und Zielregister $Z$ |
| Status      | Flags wie Übertrag, Überlauf, Null, Negativ       |

Wir erweitern diese ALU nun um zwei weitere Module – einen Speicher und ein Steuerwerk. Der Speicher nimmt unsere Befehlsworte (`AND_B` usw.) auf, jedes in einer Speicherzelle aus vier D-Flip-Flops, also einem 4-Bit-Register (VL 08). Adressleitungen wählen aus, welche Zelle beschrieben wird (Ziel) und welche ihren Inhalt über Tristate-Treiber auf die gemeinsamen Leitungen legt (Quelle).

![Bild](./images/10_CPU_Basis/RegisterImSpeicher.png)<!-- style="width: 100%; max-width: 500px" -->

![Bild](./images/10_CPU_Basis/RegisterImSpeicherII.png)<!-- style="width: 100%; max-width: 500px" -->

Analog zur ALU fassen wir auch den Speicher in einem Block-Symbol zusammen.

```text @plantUML.png
@startditaa
               +------------------+
               |c88F              |
               |     Speicher     |
               |                  |
               +-----------+------+
                           |
                           |
                           |               +-----+-----+
                           |               |  A  |  B  |
                           |        Daten  +-----+-----+
                           |     --------->+cFF4       |
                           |    Kontrolle  |           |
                           +-------------->+    ALU    |
                                   Status  |           |
                                  <--------+           |
                                           +-----------+
@endditaa
```

Wie setzen wir den Fortschritt im Programm um? Nach welcher Methodik werden die nachfolgenden Befehle aufgerufen?

Statt die Kontrollbits von außen vorzugeben, erzeugen wir intern eine Folge von Adressen. Jede Adresse zeigt auf eine Speicherzelle, in der das nächste Befehlswort steht. Die einfachste Adressberechnung ist ein Zähler – Schaltung 1 aus dem Ausgangspunkt. Er heißt **Programmzähler** (Program Counter, PC).

```text @plantUML.png
@startditaa
               +------------------+
               |c88F              |
               |     Speicher     |
               |                  |
               +-----------+------+
                       ^   |
                       |   |
+----------+  Adresse  |   |               +-----+-----+
|cF88      +-----------+   |               |  A  |  B  |
|          |               |        Daten  +-----+-----+
|          |               |     --------->+cFF4       |
|  Adress- |               |    Kontrolle  |           |
|berechnung|               +-------------->+    ALU    |
|          |                       Status  |           |
|          |                      <--------+           |
+----------+                               +-----------+
@endditaa
```

> [!WARNING] Typische Fehlvorstellung
> Der Programmzähler enthält nicht den Befehl, sondern die **Adresse** des nächsten Befehls. Den Befehl selbst holt das Steuerwerk aus dem Speicher an dieser Adresse.

Allerdings bleibt bei dieser Konfiguration der Status auf der Strecke! Soll ein Programm zum Beispiel eine Schleife verlassen, sobald ein Ergebnis null ist, muss jemand das Null-Flag auswerten und den Programmzähler dann auf eine andere Adresse setzen, statt nur weiterzuzählen – ein **Sprung**. Es genügt also nicht, Adressen hochzuzählen. Wir brauchen eine Steuerungskomponente, die die Ausführung von Befehlen anstößt und überwacht: das Steuerwerk.

```text @plantUML.png
@startditaa
               +------------------+
               |c88F              |
               |     Speicher     |
               |                  |
               +---------+-+------+
                       ^ |
                       | |
+----------+  Adresse  | |                 +-----+-----+
|cF88      +-----------+ |                 |  A  |  B  |
|          |             |          Daten  +-----+-----+
|          |   Befehl    |        -------->+cFF4       |
|  Steuer- |<------------+                 |           |
|   werk   |                     Kontrolle |    ALU    |
|          +------------------------------>+           |
|          |                               |           |
|          |                       Status  |           |
|          +<------------------------------+           |
+----------+                               +-----------+
@endditaa
```

Das Steuerwerk ist nun dafür verantwortlich:

+ die Adresse des nächsten Befehls zu bestimmen (Programmzähler weiterzählen oder springen)
+ Befehle zu holen und zu interpretieren (dekodieren)
+ die ALU über die Kontrollbits zu konfigurieren
+ die Statusinformationen auszuwerten

Wir lösen uns von dem Zugriff auf die Kontrollbits und etablieren abstrakte Befehle.

> [!IMPORTANT] Merke
> Das Steuerwerk trennt die Befehle von den einzelnen Steuerleitungen. Es holt den Befehl an der Adresse im Programmzähler, dekodiert ihn zu Kontrollbits und bestimmt anhand des Status, wo es weitergeht: **Holen – Dekodieren – Ausführen**.

**Der Programmzähler steht auf 5. Welche Aussage stimmt?**

[( )] Der Befehl, der gerade ausgeführt wird, hat das Befehlswort 5.
[(X)] Der nächste Befehl wird aus der Speicherzelle mit der Adresse 5 geholt.
[( )] Das Programm hat bereits 5 Befehle ausgeführt.
***************************************************************

Der Programmzähler enthält eine Adresse. Wie viele Befehle schon ausgeführt wurden, verrät er nicht: Nach einem Sprung kann er auf jeder beliebigen Adresse stehen.

***************************************************************

## Schritt 3 - Handhabung der Daten

    --{{0}}--
Unsere Programme rechnen bisher mit Werten, die irgendwie in den Registern stehen. Jetzt sollen die Daten aus dem Speicher kommen und Ergebnisse dorthin zurück. Dafür brauchen wir neue Befehle, und das Steuerwerk bekommt mehr zu tun.

Zwischenstand

| Stufe | Funktionalität                                                                                             | Wunschzettel                                                                                                                                                                                                                                      |
|-------|------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 0     | Addition/Subtraktion von einzelnen Werten $\color{green} \mathbf{✓}$                                       |                                                                                                                                                                                                                                                   |
| 1     | Arithmetische Einheit mit mehreren Funktionen und wählbarem Ergebnisregister      $\color{green} \mathbf{✓}$ |                                                                                                                                                                                                                                                   |
| 2     | Sequenz von Berechnungsfolgen    $\color{green} \mathbf{✓}$                                                |                                                                                                                                                                                                                                                   |
| 3     |                                                                                                            | Freie Definition von Operanden  $\color{red} \mathbf{?}$     $$\begin{aligned} & \color{red}{Reg\_A \leftarrow 3}  \\ & \color{red}{Reg\_B \leftarrow 2} \\ & ADD\_B \\ & \color{red}{Reg\_A \leftarrow -3} \\ & MUL\_B  \\ & ... \end{aligned}$$ |

Wo kommen aber die Daten her? Bislang haben wir angenommen, dass sie auf „magische“ Art und Weise in unseren Registern stehen.

```text @plantUML.png
@startditaa
               +------------------+
               |c88F              |
               |     Speicher     |
               |                  |
               +---------+-+------+
                       ^ | ^
                       | | |
+----------+  Adresse  | | |               +-----+-----+
|cF88      +-----------+ | |               |  A  |  B  |
|          |             | |        Daten  +-----+-----+
|          |   Befehl    | +-------------->+cFF4       |
|  Steuer- |<------------+                 |           |
|   werk   |                     Kontrolle |    ALU    |
|          +------------------------------>+           |
|          |                               |           |
|          |                       Status  |           |
|          |<------------------------------+           |
+----------+                               +-----------+
@endditaa
```

Im Speicher stehen nun nicht nur Befehle für die ALU, sondern auch die Daten für unsere Berechnungen. Auf diese verweisen wir mit eigenen Befehlen:

<!-- data-type="none" -->
| Befehl        | Bedeutung                       |
|---------------|---------------------------------|
| `LDA Adresse` | A ← Speicher[Adresse] (laden)   |
| `LDB Adresse` | B ← Speicher[Adresse] (laden)   |
| `STA Adresse` | Speicher[Adresse] ← A (speichern) |
| `STB Adresse` | Speicher[Adresse] ← B (speichern) |

Ein solcher Befehl braucht zwei Angaben: *was* zu tun ist und *welche Adresse* gemeint ist. Wir legen die Adresse in das Speicherwort direkt hinter dem Befehl. Die 16 Codes aus Schritt 1 sind schon vergeben, das Befehlswort muss für die neuen Befehle also breiter werden. Wie ein konkretes Befehlsformat mit Operationscode und Adressteil aussieht, legen wir in VL 11 fest.

Damit nimmt der Aufwand im Steuerwerk nochmals deutlich zu! Neben dem **Adressbus**, über den gesagt wird, welche Speicherzelle gemeint ist, gibt es nun einen **Datenbus**, über den der Inhalt zwischen Speicher und Registern fließt. Ein `LDA 10` läuft so ab:

| Schritt | Vorgang                                                                                       |
|---------|-----------------------------------------------------------------------------------------------|
| 1       | **Holen:** Befehlswort an der Adresse im Programmzähler lesen, Programmzähler + 1              |
| 2       | **Dekodieren:** Das Steuerwerk erkennt ein `LDA`, eine Berechnung ist nicht nötig.            |
| 3       | **Adresse holen:** das folgende Speicherwort (10) lesen, Programmzähler + 1                    |
| 4       | **Ausführen:** Speicherzelle 10 lesen, Inhalt über den Datenbus an Register A statt ans Steuerwerk leiten, Register A beschreiben |

Danach zeigt der Programmzähler auf den nächsten Befehl. Allgemein sieht der Zyklus aus Holen, Dekodieren und Ausführen so aus; das Befehlsregister (IR) hält den gerade geholten Befehl im Steuerwerk fest:

```text @plantUML.png
@startuml
participant "PC" as PC
participant "Speicher" as MEM
participant "Steuerwerk" as CU
participant "Register A oder B" as REG
participant "ALU" as ALU

CU -> MEM: Lese Instruktion (Adresse = PC)
MEM --> CU: IR <- Instruktion
CU -> PC: PC <- PC + 1
CU -> CU: Dekodiere, setze Steuersignale
CU -> MEM: Optional: Lese Operand(en)
MEM --> REG: Operand -> Register
CU -> ALU: Starte Operation
ALU --> REG: Ergebnis
ALU --> CU: Status (Flags)
CU -> MEM: Optional: Schreibe Ergebnis
CU -> PC: Optional: PC <- Sprungziel
@enduml
```

Offenbar haben wir jetzt zwei Kategorien von Befehlen: `ADD_A` oder `OR_B` kommen mit einem Speicherzugriff aus, dem Holen des Befehls. `LDA` oder `STB` brauchen zusätzlich die Adresse und den Zugriff auf das Datum selbst.

**Welche Befehle brauchen außer dem Holen des Befehlsworts weitere Speicherzugriffe?**

[[X]] `LDA 10`
[[ ]] `ADD_A`
[[X]] `STB 12`
[[ ]] `EOR_B`
***************************************************************

Lade- und Speicherbefehle lesen die Adresse aus dem folgenden Speicherwort und greifen dann auf die Datenzelle zu (lesend bei `LDA`, schreibend bei `STB`). ALU-Befehle arbeiten nur auf den Registern A und B.

***************************************************************

## Schritt 4 - Ein- und Ausgaben

    --{{0}}--
Ein Rechner, der nur in seinem Speicher rechnet, nützt wenig. Im letzten Schritt binden wir Ein- und Ausgabegeräte an, etwa Schalter, Lampen oder eine Tastatur.

Zwischenstand

| Stufe | Funktionalität                                                                                             | Wunschzettel                                                   |
|-------|------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------|
| 0     | Addition/Subtraktion von einzelnen Werten $\color{green} \mathbf{✓}$                                       |                                                                |
| 1     | Arithmetische Einheit mit mehreren Funktionen und wählbarem Ergebnisregister      $\color{green} \mathbf{✓}$ |                                                                |
| 2     | Sequenz von Berechnungsfolgen    $\color{green} \mathbf{✓}$                                                |                                                                |
|       | Darstellung von Programmen als Sequenzen abstrakter Befehle  $\color{green} \mathbf{✓}$                    |                                                                |
| 3     | Flexibler Zugriff auf Daten und Programme im Speicher     $\color{green} \mathbf{✓}$                       |                                                                |
|       |                                                                                                            | Ein- und Ausgabe von Daten wäre schön $\color{red} \mathbf{?}$ |

Das Steuerwerk koordiniert neben der ALU auch die Ein- und Ausgabeeinheit (E/A-Werk): Es steuert sie über Kontrollleitungen und erhält ihren Status zurück, die Daten fließen zwischen E/A-Werk und den Registern.

```text @plantUML.png
@startditaa
               +------------------+
               |c88F              |
               |     Speicher     |
               |                  |
               +---------+-+------+
                       ^ | ^
                       | | |
+----------+  Adresse  | | |               +-----+-----+
|cF88      +-----------+ | |               |  A  |  B  |
|          |             | |        Daten  +-----+-----+
|          |   Befehl    | +-------------->+cFF4       |
|  Steuer- |<------------+                 |           |
|   werk   |                     Kontrolle |    ALU    |
|          +------------------------------>+           |
|          |                               |           |
|          |                       Status  |           |
|          |<------------------------------+           |
|          |                               |           |
|          | Kontrolle                     |           |
|          +-------------+         Daten   |           |
|          |             | +-------------->|           |
|          |  Status     | |               |           |
|          |<----------+ | |               |           |
+----------+           | | |               +-----------+
                       | | |
                       | V V
               +-------+-----------+
               |c8F8               |
               |    Ein/Ausgabe    |
               |                   |
               +-------------------+
@endditaa
```

Wie spricht das Programm ein Gerät an? Dafür gibt es zwei Wege:

+ **Eigene E/A-Befehle:** Der Befehlssatz bekommt Befehle wie „lies Eingang 3“, die Geräte haben einen eigenen Adressbereich.
+ **Memory-Mapped I/O:** Die Register der Geräte belegen Adressen im selben Adressraum wie der Speicher. Ein `STA` auf eine solche Adresse gibt einen Wert aus, ein `LDA` liest einen Eingang. Neue Befehle sind nicht nötig.

> [!IMPORTANT] Merke
> Bei **Memory-Mapped I/O** erscheinen Ein- und Ausgabegeräte für das Programm wie gewöhnliche Speicherzellen: Sie werden mit denselben Lade- und Speicherbefehlen über eine Adresse angesprochen.

**Ein Rechner mit Memory-Mapped I/O soll den Wert aus Register A auf einer Lampenreihe ausgeben, die unter Adresse 200 liegt. Was genügt dafür?**

[( )] ein eigener Ausgabebefehl `OUT A`
[(X)] `STA 200`
[( )] `LDA 200`
***************************************************************

Für das Programm ist die Lampenreihe eine Speicherzelle. `STA 200` schreibt den Inhalt von A dorthin, die Hardware hinter der Adresse 200 schaltet die Lampen. `LDA 200` würde dagegen von dort lesen.

***************************************************************

## 1945: Von-Neumann-Architektur

    --{{0}}--
Was wir in vier Schritten gebaut haben, hat John von Neumann 1945 beschrieben. In der Vorlesung zum historischen Überblick haben Sie die Idee schon kennengelernt. Jetzt können wir sie mit unseren Bausteinen begründen.

John von Neumann beschrieb 1945 in seinem Aufsatz „First Draft of a Report on the EDVAC“ ein strukturelles Konzept, wonach Computerprogramme und die zu verarbeitenden Daten zusammen im gleichen Speicher abgelegt werden. [Link](https://doi.org/10.1109/85.238389) (Nachdruck mit Einführung von M. D. Godfrey, IEEE Annals of the History of Computing, 1993)

Einige der Ideen des Konzepts wurden bereits von Konrad Zuse erkannt und teilweise in der Z1 und der Z3 realisiert.

```text @plantUML.png
@startditaa
  ^  |
  |  V
+-+----+    +----------------------------+
|c8F8  |    |c88F   Speicherwerk         |
|      |<-->|   +--------+  +--------+   |
|      |    |   |Programm|  | Daten  |   |
|      |    |   +--------+  +--------+   |
|      |    +------+---------------------+
|      |        ^  |             ^
| E/A- |        :  |             |
| Werk |        |  V             V
|      |    +---+------+    +------------+
|      |    |cF88      |    | Rechenwerk |
|      |    |          |    |cFF4        |
|      |    |          |<-=-+ +--------+ |
|      |<-=-+Steuerwerk|    | |Register| |
|      |    |          +-=->| +--------+ |
|      |    |          |    | |  ALU   | |
|      |    |          |    | +--------+ |
+------+    +----------+    +------------+
@endditaa
```

Die vier Werke sind genau das, was wir heute Schritt für Schritt gebaut haben:

| Werk nach von Neumann | bei uns                                          | Schritt |
| --------------------- | ------------------------------------------------ | ------- |
| Rechenwerk            | ALU mit den Registern A und B und dem Status     | 1       |
| Steuerwerk            | holt und dekodiert Befehle, mit Programmzähler   | 2       |
| Speicherwerk          | ein Speicher für Befehle **und** Daten           | 2, 3    |
| Ein-/Ausgabewerk      | Geräte, angesprochen über das Steuerwerk         | 4       |

Dazu kommen die Prinzipien, die den Von-Neumann-Rechner ausmachen:

1. **Programm und Daten im selben Speicher**, beide binär codiert. Einem Speicherwort sieht man nicht an, ob es ein Befehl oder ein Datum ist; das entscheidet allein, ob das Steuerwerk es als Befehl holt.
2. **Sequentielle Abarbeitung:** Befehle werden nacheinander aus aufeinanderfolgenden Speicherzellen geholt; der Programmzähler zählt weiter, nur Sprünge brechen die Reihenfolge.
3. **Struktur unabhängig vom Problem:** Für eine neue Aufgabe lädt man ein neues Programm in den Speicher, statt die Maschine umzubauen – anders als beim ENIAC, der neu verkabelt werden musste (VL 01).

### Von-Neumann-Flaschenhals und Harvard-Architektur

Der gemeinsame Speicher hat einen Preis. Befehle und Daten laufen über **denselben** Weg zum Speicher und müssen nacheinander geholt werden. Ein `LDA 10` greift dreimal auf den Speicher zu, zweimal davon nur, um den Befehl und seine Adresse zu holen. Je schneller das Rechenwerk wird, desto öfter wartet es auf den Speicher. Diesen Engpass nennt man **Von-Neumann-Flaschenhals**.

Die **Harvard-Architektur** (VL 01) trennt Programm- und Datenspeicher und gibt jedem einen eigenen Bus:

```text @plantUML.png
@startditaa
           Von Neumann                                       Harvard

+-----------------------------------+     +--------------------+       +--------------------+
|c88F          Speicher             |     |c88F                |       |c88F                |
|                                   |     |  Programmspeicher  |       |   Datenspeicher    |
|   Programm     +     Daten        |     |                    |       |                    |
+-----------------+-----------------+     +---------+----------+       +----------+---------+
                  ^                                 |                             ^
                  |  ein Bus für                    |  Befehlsbus                 |  Datenbus
                  |  Befehle und Daten              |                             |
                  v                                 v                             v
+-----------------+-----------------+     +---------+-----------------------------+---------+
|cEEE             CPU               |     |cEEE                     CPU                     |
|  +-----------+   +-------------+  |     |  +---------------+         +-----------------+  |
|  |cF88       |   |cFF4         |  |     |  |cF88           |         |cFF4             |  |
|  |Steuerwerk |   | Rechenwerk  |  |     |  |  Steuerwerk   |         |   Rechenwerk    |  |
|  +-----------+   +-------------+  |     |  +---------------+         +-----------------+  |
+-----------------------------------+     +-------------------------------------------------+
@endditaa
```

Ein Harvard-Rechner kann den nächsten Befehl holen, während der aktuelle Befehl auf Daten zugreift. Dafür ist er weniger flexibel: Ein Programm kann nicht einfach wie Daten in den Speicher geschrieben und dann ausgeführt werden.

**Warum kann ein Harvard-Rechner bei gleichem Takt schneller sein als ein Von-Neumann-Rechner?**

[( )] Weil er weniger Befehle braucht.
[(X)] Weil Befehle und Daten gleichzeitig über getrennte Busse geholt werden können.
[( )] Weil sein Datenspeicher größer ist.
***************************************************************

Die Zahl der Speicherzugriffe bleibt gleich, aber sie überlappen sich: Während das Rechenwerk mit Daten arbeitet, kommt über den Befehlsbus schon der nächste Befehl.

***************************************************************

## Und im ATmega328P?

    --{{0}}--
Alle vier Schritte finden Sie im Controller auf dem Arduino Uno wieder. Wie er im Detail aufgebaut ist, sehen wir im Januar. Hier nur, wo die Begriffe von heute stecken.

| heute                         | im ATmega328P                                                                                        |
| ----------------------------- | ---------------------------------------------------------------------------------------------------- |
| ALU mit Registern A und B     | 8-Bit-ALU mit 32 Registern `r0` bis `r31` (VL 08)                                                     |
| Bit $Z$ wählt das Zielregister | Registernummer im Befehl: `add r24, r22` schreibt nach `r24`                                         |
| Status                        | Statusregister `SREG` mit C, Z (Zero), N, V u. a. (VL 09)                                            |
| Programmzähler                | Programmzähler, zeigt in den Programmspeicher                                                         |
| ein Speicher                  | **Harvard:** Programm im Flash (32 KB), Daten im SRAM (2 KB)                                         |
| Ein-/Ausgabe                  | Memory-Mapped I/O: die Port-Register liegen im Datenadressraum, `PORTB` z. B. unter Adresse `0x25`   |

Achtung, Namensgleichheit: Das Zero-Flag heißt im `SREG` ebenfalls Z. Mit dem Auswahlbit $Z$ unserer Beispiel-ALU hat es nichts zu tun.

**Ein Ausgang ist eine Adresse**

Der Sketch schaltet die LED an Pin 13 ein, ohne `pinMode` und `digitalWrite`. Er schreibt direkt in zwei Speicheradressen: `0x24` ist das Richtungsregister `DDRB`, `0x25` das Ausgaberegister `PORTB` von Port B. Pin 13 ist Bit 5 von Port B.

<div>
  <wokwi-led color="red" pin="13" port="B" label="13"></wokwi-led>
  <span id="simulation-time"></span>
</div>
```cpp       mmio.ino
// Port B ist für das Programm eine Speicherzelle
volatile uint8_t *ddrb  = (volatile uint8_t *) 0x24;
volatile uint8_t *portb = (volatile uint8_t *) 0x25;

void setup() {
  Serial.begin(9600);
  *ddrb  = 0b00100000;     // Bit 5 von Port B (Pin 13) als Ausgang
  *portb = 0b00100000;     // Bit 5 auf 1: die LED leuchtet

  Serial.print("Adresse von PORTB: 0x");
  Serial.println((uint16_t) &PORTB, HEX);   // der Name aus avr/io.h
  Serial.print("Inhalt von PORTB:  ");
  Serial.println(PORTB, BIN);
}

void loop() {}
```
@AVR8js.sketch

**Was gibt der Sketch als Adresse von `PORTB` aus, und was folgt daraus?**

[( )] eine Adresse im Flash: `PORTB` ist ein Teil des Programms
[(X)] `0x25`: `PORTB` ist dieselbe Speicherzelle, in die der Sketch über den Zeiger `portb` schreibt
[( )] keine Adresse: `PORTB` ist ein eigener Befehl des Prozessors
***************************************************************

`PORTB` ist in `avr/io.h` als Speicherzelle mit der Adresse `0x25` definiert – genau die, die der Sketch von Hand verwendet. Das ist Memory-Mapped I/O. Der ATmega328P hat zusätzlich kurze Befehle (`in`, `out`, `sbi`) für die ersten I/O-Register; der Compiler nutzt sie, wenn er kann. Beide Wege führen zum selben Register. Mehr dazu in VL 12.

***************************************************************

## Was Sie heute mitnehmen

    --{{0}}--
Diese Punkte fassen zusammen, wie aus einem Addierer Schritt für Schritt ein programmierbarer Rechner wird. Wenn Sie die Fragen darunter beantworten und die Schritte an der Tafel nachzeichnen können, sind Sie gut auf den Modellrechner der nächsten Vorlesung vorbereitet.

+ **Die ALU** bündelt logische und arithmetische Operationen sowie Schiebeoperationen. Funktionsbits wählen die Operation, ein weiteres Bit das Zielregister. Statusbits wie Übertrag, Überlauf, Null und Negativ melden Besonderheiten des Ergebnisses.
+ **Befehle statt Steuerbits:** Jede Kombination der Steuerbits erhält einen Namen wie `ADD_B` und eine Codierung (Befehlswort). Eine Folge solcher Befehlsworte im Speicher ist ein Programm.
+ **Das Steuerwerk** holt den Befehl an der Adresse im **Programmzähler**, dekodiert ihn, konfiguriert die ALU und wertet den Status aus, etwa für Sprünge. So entsteht der Zyklus aus Holen, Dekodieren und Ausführen.
+ **Daten liegen im selben Speicher wie das Programm.** Lade- und Speicherbefehle wie `LDA` oder `STA` brauchen dafür eine Adresse und zusätzliche Speicherzugriffe. Bei **Memory-Mapped I/O** erscheinen auch Ein- und Ausgabegeräte als Adressen.
+ **Von-Neumann-Architektur (1945):** Rechenwerk, Steuerwerk, ein gemeinsames Speicherwerk für Programm und Daten sowie ein Ein-/Ausgabewerk. Der gemeinsame Weg zum Speicher ist ihr Engpass. Die **Harvard-Architektur** trennt Programm- und Datenspeicher; der ATmega328P ist so aufgebaut.

**Prüfen Sie sich:**

+ Welche Funktionalität sollte eine ALU bereitstellen, und welche Statusinformationen liefert sie?
+ Wie werden Befehle wie `ADD_B` aus den Steuerleitungen der ALU gebildet, codiert und im Speicher abgelegt?
+ Wie entwickelt sich ein einfacher Addierer schrittweise zu einer vollständigen CPU? Nennen Sie die Zwischenstufen.
+ Welche Aufgaben hat das Steuerwerk, und was steht im Programmzähler?
+ Warum braucht ein `LDA` mehr Schritte als ein `ADD_A`?
+ Aus welchen Bausteinen besteht ein Rechner nach von Neumann, und was ist der Von-Neumann-Flaschenhals?
+ Was versteht man unter Memory-Mapped I/O, und wo begegnet es Ihnen im ATmega328P?

## Hausaufgaben

Die Übung am 14. bzw. 17.12. behandelt Rechnerarithmetik und den Weg zur CPU (VL 09 und 10). Teil A prüfen Sie direkt hier, Teil B bringen Sie in die Übung mit (Blatt 3, Aufgabe 4).

**Teil A – mit Selbstkontrolle**

**Aufgabe 1: Befehlswort**

**Welches Befehlswort der Beispiel-ALU verknüpft A und B mit UND und legt das Ergebnis in Register B ab?**

[[0011]]
***************************************************************

AND hat die Funktionsbits 001, Ziel B heißt $Z = 1$: `AND_B` = 0011.

***************************************************************

**Aufgabe 2: Ein Programm lesen**

Vorbereitung: A ← 3, B ← 0. Das Programm lautet `ADD_B`, `ADD_B`, `ADD_B`. **Welcher Wert steht danach in Register B?**

[[9]]
***************************************************************

Jedes `ADD_B` rechnet B ← A + B: 3, 6, 9. Dreimal A addieren heißt $3 \cdot A$ – eine Multiplikation durch wiederholte Addition.

***************************************************************

**Aufgabe 3: Statusbits**

A = 5, B = 5. Die ALU führt `SUB_A` aus. **Welches Flag wird gesetzt?**

[( )] Überlauf
[(X)] Null
[( )] Negativ
***************************************************************

$5 - 5 = 0$, alle Ergebnisbits sind 0. Das Null-Flag ist genau das, was ein Steuerwerk für eine Entscheidung wie „sind beide Werte gleich?“ auswertet.

***************************************************************

**Teil B – für die Übung**

**Aufgabe 4: Ein Programm im Rechner aus VL 10 (Blatt 3, Aufgabe 4)**

`LDA`, `LDB` und `STA` tragen ihre Adresse im folgenden Speicherwort. Der Programmzähler steht auf 0, im Speicher steht

<!-- data-type="none" -->
| Adresse | Inhalt  |
| ------- | ------- |
| 0       | `LDA`   |
| 1       | 10      |
| 2       | `LDB`   |
| 3       | 11      |
| 4       | `ADD_A` |
| 5       | `STA`   |
| 6       | 12      |
| 7–9     | …       |
| 10      | 3       |
| 11      | 4       |
| 12      | 0       |

1. Was berechnet das Programm, und welcher Wert steht danach wo?
2. Beschreiben Sie für `LDA 10` und für `ADD_A` die Schritte Holen, Dekodieren, Ausführen. Wer zeigt jeweils auf den nächsten Befehl?
3. Zählen Sie die Speicherzugriffe des gesamten Programms. Wie viele davon dienen dem Holen von Befehlen?
4. Was würde sich bei 3. in einer Harvard-Architektur ändern, und warum?
5. Im Rechner aus VL 10 erscheinen Ein-/Ausgabegeräte wie Speicheradressen. Wie heißt das Prinzip, und was bedeutet es für das Programm?

## Nächste Vorlesung

Am **Mittwoch, 16.12.**, wird aus dem Blockschaltbild ein konkreter Rechner: der Modellrechner. Wir legen Wortbreite und Befehlsformat fest, lernen die Register zwischen Steuerwerk und Speicher kennen und beschreiben den Befehlszyklus Schritt für Schritt. Danach setzen wir das Steuerwerk als Schaltwerk um, so wie die Automaten aus VL 07.

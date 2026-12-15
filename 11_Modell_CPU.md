<!--

author:   Sebastian Zug & André Dietrich & Fabian Bär & Claude Code (Opus 5.5)
email:    sebastian.zug@informatik.tu-freiberg.de & andre.dietrich@informatik.tu-freiberg.de & fabian.baer@student.tu-freiberg.de
version:  0.1.2
language: de
narrator: Deutsch Female

import:   https://raw.githubusercontent.com/liascript-templates/plantUML/master/README.md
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

script:   https://tubaf-ifi-liascript.github.io/VL_EingebetteteSysteme/programs/assembler/assembler.js

simulator: <iframe src="https://tubaf-ifi-liascript.github.io/VL_EingebetteteSysteme/programs/@0" style="width: 100%; aspect-ratio: 1160 / 925; border: 1px solid #ccc;"></iframe>

assembler: @assembler_(@uid,auto,100)

assembler.mit: @assembler_(@uid,@0,@1)

@assembler_
<script>
(function () {
  // @0: eindeutige ID, @1: Speicherausschnitt ab Adresse (hex) oder auto, @2: Takte pro Bild
  const SIM = "https://tubaf-ifi-liascript.github.io/VL_EingebetteteSysteme/programs/computer/index.html";
  const raw = String.raw`@input`;
  // Tabs zu Leerzeichen; Kommentare "@ …" und "; …" auch am Zeilenende entfernen
  const src = raw.replace(/\t/g, " ").split("\n")
                 .map(l => l.replace(/;.*$/, "").replace(/(^|\s)@(\s.*)?$/, "$1")).join("\n");
  const h = (n, d) => (n >>> 0).toString(16).toUpperCase().padStart(d, "0");
  const b = n => h(n, 4).split("").map(x => parseInt(x, 16).toString(2).padStart(4, "0")).join(" ");
  let lines, resolved, words;
  try {
    lines = assembleStep1(src);
    resolved = assembleStep2(assembleStep1(src));
    words = assemble(src);
  } catch (e) {
    console.error("Fehler im Programm: " + e.message.replace("unknown word", "unbekanntes Wort"));
    return "LIA: stop";
  }
  // Adressen der Quelltextzeilen bestimmen (wie im Assembler)
  const rows = [], seen = {}, labels = {}, warn = [];
  let addr = 0, label = "";
  for (const l of lines) {
    let t = l.slice();
    if (t[0].endsWith(":")) {
      const name = t[0].slice(0, -1);
      const n = Math.floor(name * 1);
      if (isNaN(n)) {
        if (labels[name]) warn.push("Sprungmarke " + name + " ist doppelt definiert, es gilt die letzte.");
        labels[name] = true;
        label = name;
      } else addr = n;
      t = t.slice(1);
      if (t.length === 0) continue;
    }
    if (seen[addr]) warn.push("Adresse 0x" + h(addr, 3) + " ist doppelt belegt, die spätere Zeile gewinnt.");
    seen[addr] = true;
    rows.push({ addr: addr, label: label, text: t.join(" ") });
    label = "";
    addr++;
  }
  // Werte, die der Assembler stillschweigend abschneiden würde
  for (const r of rows) {
    const l = resolved[r.addr] || [];
    const isOp = OPCODES.indexOf((l[0] + "").toUpperCase()) >= 0;
    const v = (isOp ? l[1] : l[0]) * 1;
    if (isOp && l.length > 1 && (v < 0 || v > 0xFFF || !Number.isInteger(v)))
      warn.push("0x" + h(r.addr, 3) + ": Adresse " + l[1] + " passt nicht in 12 Bit.");
    if (!isOp && (v < -0x8000 || v > 0xFFFF || !Number.isInteger(v)))
      warn.push("0x" + h(r.addr, 3) + ": Datenwort " + l[0] + " passt nicht in 16 Bit.");
  }
  let html = "<table class='lia-table'><tr><th>Adresse</th><th>Speicherinhalt</th><th>Hex</th><th>Zeile</th></tr>";
  let last = -1;
  for (const r of rows) {
    if (last >= 0 && r.addr !== last + 1) html += "<tr><td>…</td><td></td><td></td><td></td></tr>";
    const w = words[r.addr] || 0;
    html += "<tr><td><code>0x" + h(r.addr, 3) + "</code></td><td><code>" + b(w) + "</code></td><td><code>" + h(w, 4)
          + "</code></td><td><code>" + (r.label ? r.label + ": " : "") + r.text + "</code></td></tr>";
    last = r.addr;
  }
  html += "</table>";
  const prg = words.map(w => h(w, 4)).join("");
  const memParam = "@1".trim();
  const mem = /^[0-9a-fA-F]+$/.test(memParam) ? memParam : h(Math.max(0, last - 12), 3);
  const url = SIM + "#prg=" + prg + "&mem=" + mem + "&tpf=" + ("@2".trim() || "100") + "&run=1";
  html += "<iframe src='" + url + "' style='width: 100%; aspect-ratio: 1160 / 925; border: 1px solid #ccc;'></iframe>";
  html += "<p><a href='" + url + "' target='_blank'>Simulator in eigenem Fenster öffnen</a></p>";
  document.getElementById("asm_@0").innerHTML = html;
  for (const w of warn) console.warn(w);
  console.log("Übersetzt: " + rows.length + " Speicherworte, Simulator unten gestartet. Speicherausschnitt ab 0x" + mem + " = Zeile " + parseInt(mem, 16) + ".");
  return "LIA: stop";
})()
</script>

<div id="asm_@0"></div>
@end
-->

[![LiaScript](https://raw.githubusercontent.com/LiaScript/LiaScript/master/badges/course.svg)](https://liascript.github.io/course/?https://raw.githubusercontent.com/TUBAF-IfI-LiaScript/VL_EingebetteteSysteme/master/11_Modell_CPU.md#1)

# Modell CPU

| Parameter                | Kursinformationen                                                                                                                                                                          |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Veranstaltung:**       | @config.lecture                                                                                          |
| **Semester:**            | @config.semester                                                                                         |
| **Hochschule:**          | `Technische Universität Freiberg`                                                                        |
| **Inhalte:**             | `Modellrechner, Befehlszyklus, Register-Transfer-Sprache, Steuerwerk, Mikroprogramme, Ausblick Pipeline` |
| **Link auf GitHub:**     | https://github.com/TUBAF-IfI-LiaScript/VL_EingebetteteSysteme/blob/master/11_Modell_CPU.md             |
| **Autoren:**             | @author                                                                                                  |

![](https://media.giphy.com/media/10PNyg7YOcaBQA/giphy-downsized.gif)

---------------------------------------------------------------------

**Lernziele:** Nach dieser Vorlesung können Sie

+ Befehls- und Datenformat des Modellrechners erklären und ein kurzes Assemblerprogramm für ihn schreiben,
+ die Register des Modellrechners benennen und den Befehlszyklus aus Holen, Dekodieren und Ausführen Takt für Takt in Register-Transfer-Sprache beschreiben,
+ erklären, wie das Steuerwerk als Schaltwerk aus Taktgenerator, Befehlsdekoder, Status-Flip-Flops und Schaltnetz aufgebaut ist,
+ ein festverdrahtetes mit einem mikroprogrammierten Steuerwerk sowie horizontale mit vertikaler Mikroprogrammierung vergleichen,
+ begründen, warum der ATmega328P einen Befehl in einem Takt ausführt, wo der Modellrechner 16 Taktschritte braucht (Register statt Akkumulator, Harvard, Pipeline).

<!-- kurslandkarte:knopf-start -->

<a href="https://tubaf-ifi-liascript.github.io/VL_EingebetteteSysteme/kurslandkarte/#termin=11" style="display: inline-block; padding: 0.5em 1.1em; background-color: #00718A; color: #ffffff; text-decoration: none; font-family: 'IBM Plex Sans', 'Segoe UI', system-ui, sans-serif; font-weight: 600;">🗺️ Diese Vorlesung in der Kurslandkarte →</a>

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
  Ebene 3  | Instruktionsset            |     Maschinensprache  ◀══ Befehlsformate
           +----------------------------+

           +----------------------------+  -.       ╔═══════════════╗
  Ebene 2  | Mikroarchitektur           |   |    ◀══║ HIER SIND WIR!║
           +----------------------------+   |       ╚═══════════════╝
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

    --{{0}}--
So endete die letzte Vorlesung: ein Steuerwerk, das Befehle aus dem Speicher holt, eine ALU mit den Registern A und B, Speicher und Ein-/Ausgabe. Heute machen wir daraus einen Rechner, den man Takt für Takt verfolgen kann.

Das Bild zeigt den Rechner aus VL 10. Der Prozessor besteht aus zwei Teilen:

1. dem **Steuerwerk**: Es liest die Befehle, dekodiert sie und hält die Reihenfolge ein. Der Programmzähler bestimmt, welcher Befehl als Nächstes kommt. Die Ablaufsteuerung erzeugt für jeden Befehl die Steuersignale, um Daten zu lesen, im Datenpfad zu bearbeiten und die Ergebnisse zu speichern.
2. dem **Datenpfad** (Rechenwerk): der ALU und den Registern, in denen Daten während der Verarbeitung liegen. Er meldet Statussignale an das Steuerwerk zurück, etwa „Ergebnis negativ“. Davon hängen bedingte Sprünge ab.

Offen blieb in VL 10, wie das Steuerwerk intern arbeitet. Dafür entwerfen wir heute einen vollständigen **Modellrechner**. Er ist so einfach, dass wir jeden Takt aufschreiben können, und hat die gleiche Struktur wie echte Prozessoren.

> [!IMPORTANT] Merke: Was sich gegenüber VL 10 ändert
>
> | VL 10                                                     | heute: Modellrechner                                                                       |
> | --------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
> | zwei Register A und B, das Bit $Z$ wählt das Ziel         | nur **ein** Register A, der **Akkumulator**; das Ergebnis landet immer in A                 |
> | beide Operanden stehen in Registern                       | der zweite Operand kommt direkt **aus dem Speicher**: `ADD addr` rechnet $A + M[addr]$     |
> | 4-Bit-Befehlswort, die Adresse steht im folgenden Wort    | **16-Bit-Befehlswort**: 4 Bit Opcode und 12 Bit Adresse in **einem** Wort                  |
> | Steuerwerk als Kasten                                     | Steuerwerk mit Programmzähler, Befehlsregister, **MAR** und **MBR**, Takt für Takt         |
>
> Warum nur ein Register? Mit einem einzigen Register muss kein Befehl angeben, mit welchem Register er arbeitet. Alle 12 Adressbits bleiben für den Speicher. So waren frühe Minirechner wie die PDP-8 (1965) gebaut: ein Akkumulator, Schalter an der Frontplatte und ein Befehlssatz, der auf eine Seite passt.

Wo fangen wir an?

## Wortformate

Um einen konkreten Maschinenbefehlssatz festlegen zu können, müssen die Randbedingungen unseres Prozessors betrachtet werden. Ein entscheidender Parameter ist die Wortbreite der Speicherschnittstelle. Die Wortbreite der Speicherschnittstelle bestimmt,
wie viele Bits in einem Speicherzugriff zwischen Prozessor und Speicher transferiert
werden können. Der intuitive Ansatz, diese Schnittstelle möglichst breit zu machen,
hat weitreichende Auswirkungen auf die Rechnerarchitektur insgesamt.

> Was nützt es, wenn wir zwar die Daten schnell aus dem Speicher lesen können, diese aber nur mit der halben Breite verarbeiten?
> Die Wortbreite des Speicher und der Breite der Verarbeitungseinheiten des Prozessors müssen abgestimmt sein.

Da Befehle und Daten **in unserem Modellrechner** in ein- und demselben Schreib/Lesespeicher stehen, muss die Wortbreite der Speicherschnittstelle auch für das Befehlswort berücksichtigt werden. Für unseren Modellrechner wählen wir eine Wortbreite von 16 Bit.

Welche Befehle soll unser Modellrechner nativ umsetzen können? Wir gehen von einem einfachen System aus, das arithmetisch/logische Operationen umsetzt, Sprünge realisiert, Eingaben von einem Schalterfeld liest und Werte ausgibt. Mit 4 Bit lassen sich $2^4 = 16$ Befehle codieren:

| Opcode | Mnemonic | Operand | Beschreibung                                                                                                                                                                |
| ------ | -------- | ------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0000   | HLT      |         | (Halt) Hält den Rechner an. Er kann nur von Hand wieder gestartet werden und setzt dann beim nächsten Befehl fort.                                                          |
| 0001   | JMA      | addr    | (Jump on Minus) Bedingter Sprung: Ist A negativ ($A_{15} = 1$), wird `addr` in den Programmzähler geladen und der nächste Befehl von `addr` geholt. Sonst geht es mit dem folgenden Befehl weiter. |
| 0010   | JMP      | addr    | (Jump) Unbedingter Sprung: `addr` wird in den Programmzähler geladen.                                                                                                       |
| 0011   | JSR      | addr    | (Jump to Subroutine) Unterprogrammsprung: Der Programmzähler, also die Adresse des folgenden Befehls, wird nach A kopiert, dann wird `addr` in den Programmzähler geladen.   |
| 0100   | SWR      |         | (Switch Register) Der Zustand der 16 Schalter an der Frontplatte wird nach A geladen.                                                                                        |
| 0101   | RAL      |         | (Rotate A Left) A wird um eine Stelle zyklisch nach links rotiert: Bit $A_{15}$ wandert nach $A_0$.                                                                           |
| 0110   | –        |         | frei. Eingaben liest der Modellrechner nur über die Schalter (`SWR`); ein Eingabegerät, das meldet, wann neue Daten bereitstehen, hat er nicht. Den freien Opcode nutzt Hausaufgabe 4. |
| 0111   | OUT      |         | (Output) A wird in das Ausgaberegister kopiert, z. B. auf eine Lampenreihe.                                                                                                  |
| 1000   | NOT      |         | A wird bitweise invertiert (Einerkomplement).                                                                                                                                |
| 1001   | LDA      | addr    | (Load A) $A \leftarrow M[addr]$                                                                                                                                              |
| 1010   | STA      | addr    | (Store A) $M[addr] \leftarrow A$                                                                                                                                             |
| 1011   | ADD      | addr    | $A \leftarrow A + M[addr]$, der alte Inhalt von A wird überschrieben.                                                                                                        |
| 1100   | XOR      | addr    | $A \leftarrow A \oplus M[addr]$, bitweise                                                                                                                                    |
| 1101   | AND      | addr    | $A \leftarrow A \land M[addr]$, bitweise                                                                                                                                     |
| 1110   | IOR      | addr    | (Inclusive OR) $A \leftarrow A \lor M[addr]$, bitweise                                                                                                                       |
| 1111   | NOP      |         | (No Operation) Es passiert nichts außer dem Weiterzählen des Programmzählers.                                                                                                |

Der Befehlssatz kennt keine Subtraktion und keinen Rechtsshift. Beides muss ein Programm aus `NOT`, `ADD` und `RAL` zusammensetzen.

Nun muss das Befehlswort in ein Feld für den Operationscode und ein Feld für die Adresse des Operanden aufgeteilt werden. Mit 16 Bit für die Adresse könnten wir $2^{16}$ = 64 K Worte adressieren. Jedes Bit, das wir für den Opcode brauchen, halbiert diesen Wert. Als Kompromiss zwischen der Größe des Adressraums und einem Befehlssatz mit den wesentlichen arithmetisch/logischen Operationen teilen wir so auf:

Befehlsformat:

```text @plantUML.png
@startditaa
15         12 11                             0
+------------+-------------------------------+
|c00F OPCODE | cFF0 Operandenadresse         |
+------------+-------------------------------+
@endditaa
```

Datenformat:

```text @plantUML.png
@startditaa
15                                           0
+--------------------------------------------+
| cFF0 Datensatz                             |
+--------------------------------------------+
@endditaa
```

Negative Zahlen werden im Zweierkomplement dargestellt (VL 09). Ein Wort ist negativ, wenn Bit 15 gesetzt ist; genau dieses Bit prüft `JMA`.

Befehl und Datum haben dieselbe Breite, man sieht einem Speicherwort nicht an, was es ist (VL 10). Das Wort `1011 0000 1000 0010` ist als Befehl `ADD 0x082`, als Zahl $-20350$.

**Wie viele Speicherworte kann der Modellrechner mit seinem Adressfeld ansprechen?**

[[4096]]
***************************************************************

Das Adressfeld hat 12 Bit, also $2^{12} = 4096$ Worte zu je 16 Bit. Bräuchte der Opcode ein fünftes Bit, blieben 11 Adressbits und nur noch 2048 Worte.

***************************************************************

## Wie sieht ein Programm dann aus?

> **Aufgabe:** Implementieren Sie einen variablen Rechtsshift: Der Nutzer gibt an, um wie viele Stellen (0 bis 15) ein Wort zyklisch nach rechts rotiert werden soll.

> **Herausforderung:** Der Modellrechner kann nur um eine Stelle nach links rotieren (`RAL`). Der Rechtsshift muss in Software entstehen.

Die Idee: Ein 16-Bit-Wort, das 16-mal nach links rotiert wird, ist wieder das alte Wort. Eine Rotation um $AR$ Stellen nach rechts ist deshalb dasselbe wie $16 - AR$ Rotationen nach links.

Unser Rechner hat nur ein Register A. Alle Variablen und Konstanten liegen im Speicher und werden von dort geladen; einen Befehl mit einer Konstante im Befehlswort (Direktoperand) gibt es nicht. Das Programm belegt die 16 Speicherworte `0x010` bis `0x01F`, die Daten liegen ab `0x080`. Adressen schreiben wir hexadezimal, 12 Bit sind drei Hex-Ziffern.

<!-- data-type="none" -->
| Adresse | Speicherinhalt        | Programmzeilen                                         | Kommentar                                             |
| ------- | --------------------- | ------------------------------------------------------ | ----------------------------------------------------- |
| `0x010` | `1001 0000 1000 0001` | `      LDA AR `<!-- style="white-space: pre;"-->      | A ← Anzahl der Rechtsshifts                           |
| `0x011` | `1000 0000 0000 0000` | `      NOT    `<!-- style="white-space: pre;"-->      | Einerkomplement                                       |
| `0x012` | `1011 0000 1000 0010` | `      ADD EINS`<!-- style="white-space: pre;"-->     | \+ 1 ergibt das Zweierkomplement: A = −AR             |
| `0x013` | `1011 0000 1000 0100` | `      ADD K15`<!-- style="white-space: pre;"-->      | A = 15 − AR                                           |
| `0x014` | `1010 0000 1000 0011` | `      STA TMP`<!-- style="white-space: pre;"-->      | Zähler TMP für die Linksrotationen                    |
| `0x015` | `1001 0000 1000 0000` | `NEXT: LDA D  `<!-- style="white-space: pre;"-->      | Datum laden                                           |
| `0x016` | `0101 0000 0000 0000` | `      RAL    `<!-- style="white-space: pre;"-->      | eine Stelle nach links rotieren                       |
| `0x017` | `1010 0000 1000 0000` | `      STA D  `<!-- style="white-space: pre;"-->      | Datum zurückschreiben                                 |
| `0x018` | `1001 0000 1000 0010` | `      LDA EINS`<!-- style="white-space: pre;"-->     | Konstante 1 laden ...                                 |
| `0x019` | `1000 0000 0000 0000` | `      NOT    `<!-- style="white-space: pre;"-->      | ... komplementieren ...                               |
| `0x01A` | `1011 0000 1000 0010` | `      ADD EINS`<!-- style="white-space: pre;"-->     | ... und 1 addieren: A = −1                            |
| `0x01B` | `1011 0000 1000 0011` | `      ADD TMP`<!-- style="white-space: pre;"-->      | A = TMP − 1                                           |
| `0x01C` | `1010 0000 1000 0011` | `      STA TMP`<!-- style="white-space: pre;"-->      | Zähler zurückschreiben (A bleibt erhalten)            |
| `0x01D` | `0001 0000 0001 1111` | `      JMA DONE`<!-- style="white-space: pre;"-->     | Zähler negativ: fertig                                |
| `0x01E` | `0010 0000 0001 0101` | `      JMP NEXT`<!-- style="white-space: pre;"-->     | sonst nächste Rotation                                |
| `0x01F` | `0000 0000 0000 0000` | `DONE: HLT    `<!-- style="white-space: pre;"-->      | Halt; bei Befehlen ohne Operand sind die Adressbits 0 |

Der Speicherauszug dazu, für $D = 13$ und $AR = 5$:

<!-- data-type="none" -->
| Adresse | Daten                 | Bemerkung                              |
| ------- | --------------------- | -------------------------------------- |
| `0x080` | `0000 0000 0000 1101` | D: das zu rotierende Wort              |
| `0x081` | `0000 0000 0000 0101` | AR: Anzahl der Rechtsshifts            |
| `0x082` | `0000 0000 0000 0001` | EINS: Konstante 1                      |
| `0x083` | `0000 0000 0000 0000` | TMP: Zähler der restlichen Rotationen  |
| `0x084` | `0000 0000 0000 1111` | K15: Konstante 15                      |

Warum 15 und nicht 16? Die Schleife rotiert **zuerst** und zählt **dann** herunter. Sie bricht erst ab, wenn TMP negativ wird, also nach $TMP + 1 = 16 - AR$ Rotationen.

**Wie oft führt das Programm den Befehl `RAL` aus, wenn $AR = 3$ ist?**

[[13]]
***************************************************************

TMP startet bei $15 - 3 = 12$. Die Schleife rotiert bei TMP = 12, 11, …, 0, das sind 13 Rotationen. Danach ist TMP = −1 und `JMA` springt zu `DONE`. 13 Rotationen nach links sind 3 nach rechts.

***************************************************************

> [!TIP] Ausprobieren
>
> Unten steht dasselbe Programm in der Schreibweise des Assemblers von Fabian Bär. Ein Klick auf „Ausführen“ übersetzt es, zeigt den Speicherinhalt wie in der Tabelle oben und lädt ihn in den Simulator des Modellrechners, der sofort losläuft. An Adresse 0 steht `JMP START`, denn der Simulator beginnt bei 0. Der Speicherausschnitt rechts zeigt die Adressen **dezimal**: `0x080` ist Zeile 128.
>
> In einer früheren Fassung dieser Folie stand als Konstante 16 statt 15. Ändern Sie die Zeile `K15: 15` in `K15: 16`, führen Sie das Programm erneut aus und vergleichen Sie das Ergebnis in Zeile 128.

```asm
0:     JMP START
@ Programm ab 0x010
0x010:
START: LDA AR
       NOT
       ADD EINS
       ADD K15
       STA TMP
NEXT:  LDA D
       RAL
       STA D
       LDA EINS
       NOT
       ADD EINS
       ADD TMP
       STA TMP
       JMA DONE
       JMP NEXT
DONE:  HLT
@ Daten ab 0x080
0x080:
D:     13
AR:    5
EINS:  1
TMP:   0
K15:   15
```
@assembler

> [!NOTE] Schreibweise des Assemblers
>
> + Eine Zeile enthält einen Befehl (`LDA AR`, `NOT`) oder ein Datenwort (`13`). Groß- und Kleinschreibung ist bei Befehlen egal.
> + `NAME:` am Zeilenanfang ist eine **Sprungmarke**; sie steht für die Adresse dieser Zeile. Bei Marken zählt die Schreibweise: `AR` und `ar` sind verschieden. Eine Marke darf auch als Datenwort stehen, dann wird ihre Adresse gespeichert.
> + `0x080:` allein legt die Adresse der folgenden Zeilen fest.
> + **Zahlen ohne Präfix sind dezimal**: `LDA 80` meint Adresse 80 = `0x050`. Hexadezimal mit `0x`, binär mit `0b`. Negative Zahlen werden im 16-Bit-Zweierkomplement abgelegt: `-10` ergibt `FFF6`.
> + Adressen haben 12 Bit, Datenworte 16 Bit. Was nicht passt, schneidet der Assembler ab; das Programmfeld warnt dann.
> + Kommentare beginnen mit `@ ` oder `;`.
>
> Mehr steht unter [Beispiele](https://tubaf-ifi-liascript.github.io/VL_EingebetteteSysteme/programs/assembler/beispiele.html), auch Makros.

**Was steht nach dem Lauf mit der Konstante 16 an Adresse `0x080`?**

[( )] `0110 1000 0000 0000`, dasselbe wie mit 15
[(X)] `1101 0000 0000 0000`, D ist nur um 4 Stellen nach rechts rotiert
[( )] `0000 0000 0000 1101`, D ist unverändert
***************************************************************

Mit 16 läuft die Schleife $17 - AR$-mal, eine Rotation zu viel. Das Ergebnis ist ein Rechtsshift um $AR - 1$ Stellen. Ein solcher Fehler um eins (*off by one*) entsteht leicht, wenn man nicht genau festlegt, ob eine Schleife vor oder nach dem Zählen prüft.

***************************************************************

### Vom C-Code zum Modellrechner

In den seltensten Fällen programmieren wir einen Rechner in Assembler. Ein Compiler übersetzt eine Hochsprache wie C in die Befehle des Prozessors.

> **Aufgabe:** Setzen Sie das folgende Fragment eines C-Programms in Assembler für unseren Modellrechner um. `var` liegt an Adresse `0x081`.

```c
int var = -10;

if (var < 0) {
  var++;
  ausgeben(var);   // Ausgabe auf der Lampenreihe: Befehl OUT
}
stop();            // Befehl HLT
```

{{1}}
<section>

<!-- data-type="none" -->
| Adresse | Speicherinhalt        | Programmzeilen                                       | Kommentar                                      |
| ------- | --------------------- | ---------------------------------------------------- | ---------------------------------------------- |
| `0x010` | `1001 0000 1000 0001` | `      LDA VAR `<!-- style="white-space: pre;"-->   | A ← var                                        |
| `0x011` | `0001 0000 0001 0011` | `      JMA IF  `<!-- style="white-space: pre;"-->   | var < 0: zum Then-Zweig springen               |
| `0x012` | `0000 0000 0000 0000` | `      HLT     `<!-- style="white-space: pre;"-->   | sonst anhalten                                 |
| `0x013` | `1011 0000 1000 0010` | `IF:   ADD EINS`<!-- style="white-space: pre;"-->   | A = var + 1                                    |
| `0x014` | `1010 0000 1000 0001` | `      STA VAR `<!-- style="white-space: pre;"-->   | var++ zurückschreiben                          |
| `0x015` | `0111 0000 0000 0000` | `      OUT     `<!-- style="white-space: pre;"-->   | A auf der Lampenreihe ausgeben                 |
| `0x016` | `0000 0000 0000 0000` | `      HLT     `<!-- style="white-space: pre;"-->   | anhalten                                       |
| …       |                       |                                                      |                                                |
| `0x081` | `1111 1111 1111 0110` | `VAR:  -10     `<!-- style="white-space: pre;"-->   | var = −10 im 16-Bit-Zweierkomplement           |
| `0x082` | `0000 0000 0000 0001` | `EINS: 1       `<!-- style="white-space: pre;"-->   | Konstante 1                                    |

Das `if` wird zu einem bedingten Sprung. Der Rechner kennt nur „springe, wenn negativ“: Ist `var` negativ, springt `JMA` zum Then-Zweig hinter dem Sprungziel; sonst läuft das Programm weiter zum `HLT` direkt dahinter. Nach dem Lauf zeigt das Ausgaberegister `1111 1111 1111 0111`, also −9. Was passiert mit `VAR: 10`?

```asm
0:     JMP 0x010
0x010:
       LDA VAR
       JMA IF
       HLT
IF:    ADD EINS
       STA VAR
       OUT
       HLT
0x081:
VAR:   -10
EINS:  1
```
@assembler

</section>

{{2}}
<section>

> [!NOTE]
> Unser Modellrechner ist ein Lehrmodell. Vergleichen Sie den Befehlssatz eines realen Systems: [Datenblatt ATmega328P](https://ww1.microchip.com/downloads/en/DeviceDoc/ATmega48A-PA-88A-PA-168A-PA-328-P-DS-DS40002061B.pdf), Kapitel „Instruction Set Summary“, oder die [x86-Befehlsliste](https://en.wikipedia.org/wiki/X86_instruction_listings). Was ein Compiler aus demselben C-Code macht, hängt von der Architektur ab; ausprobieren können Sie das auf [godbolt.org](https://godbolt.org/). Den ATmega328P sehen wir uns am Ende der Vorlesung an.

</section>

## Elemente des Modellrechners

Die Elemente des Rechners lassen sich wie in VL 10 in vier Gruppen einteilen: Speicher, Rechenwerk, Steuerwerk und Ein-/Ausgabe.

Fabian Bär hat als Student eine Sammlung von [Simulationen](https://tubaf-ifi-liascript.github.io/VL_EingebetteteSysteme/programs/) gebaut, die das Zusammenspiel der Komponenten zeigt: Speicher, Rechenwerk, den Rechner zum Takten von Hand und mit Mikroprogramm sowie einen [Assembler](https://tubaf-ifi-liascript.github.io/VL_EingebetteteSysteme/programs/assembler/index.html). Der Assembler steckt auch hinter den Programmfeldern in dieser Vorlesung.

### Speicherbezogene Komponente

```text @plantUML.png
@startditaa
+-----------------------------------------------------+
| Speicherbezogene Komponenten                        |
| c88F                                                |
| +-----------+                                       |
| |Memory     |                                       |
| |           |<-----------------------+              |
| +-----------+                        |              |
|     |  ^                             |              |
| 15  V  |              0   11         |          0   |
| +------+---------------+ +-----------+-----------+  |
| |Memory Buffer Register| |Memory Address Register|  |
| |                      | |                       |  |
| +----------------------+ +-----------------------+  |
+-----------------------------------------------------+

@endditaa
```

In einem Speicherzyklus muss der Prozessor zunächst eine Adresse liefern, die während des gesamten Speicherzyklus anliegen muss. Für einen Schreibzyklus betrifft dies auch das entsprechend abzulegende Datum. Bei einem Lesezyklus steht das gewünschte Wort erst mit einer gewissen Verzögerung an der Schnittstelle zur Verfügung. Da der Speicher sowohl zum Schreiben als auch zum Auslesen eines Wortes länger braucht als die Zeit, in der der Prozessor eine elementare Operation ausführen kann, sind zwei Pufferregister vorgesehen:

1. Das **Speicher-Adress-Register** (MAR, Memory Address Register) nimmt die Adresse zu Beginn des Speicherzyklus auf. Es ist 12 Bit breit, wir können also $2^{12}$ Adressen ansprechen.
2. Das **Speicher-Puffer-Register** (MBR, Memory Buffer Register) ist 16 Bit breit. Beim Schreiben legt der Prozessor das Datenwort hier ab, der (langsame) Speicher übernimmt es unter der Adresse im MAR. Beim Lesen stößt der Prozessor den Lesevorgang an und holt das Wort später aus dem MBR.

Durch MBR und MAR sind Prozessor und Speicher bezüglich ihrer Zykluszeiten weitgehend entkoppelt.

**Warum liest der Prozessor ein Speicherwort nicht direkt in das Register A, sondern über das MBR?**

[( )] Weil A nur 12 Bit breit ist.
[(X)] Weil der Speicher langsamer ist als ein Prozessortakt: Adresse und Datum müssen über mehrere Takte stabil anliegen, ohne A zu blockieren.
[( )] Weil der Speicher nur Befehle, aber keine Daten liefern kann.
***************************************************************

MAR und MBR puffern Adresse und Datum für die Dauer des Speicherzyklus. Inzwischen kann der Prozessor andere Schritte ausführen, etwa den Programmzähler erhöhen. A ist 16 Bit breit wie das MBR.

***************************************************************

[Simulator des Speichers mit MAR und MBR](https://tubaf-ifi-liascript.github.io/VL_EingebetteteSysteme/programs/memory/index.html)

### Datenpfadbezogene Komponente

Der Datenpfad besteht aus der ALU, dem allgemeinen Register A (Akkumulator) und dem Hilfsregister Z. Dazu kommen das Schalterregister SWR als Eingabe und das Ausgaberegister OUT, z. B. eine Lampenreihe. Die zweistelligen arithmetischen und logischen Befehle haben alle die Form

`OPCODE addr`

Der eine Operand steht in A, der zweite wird aus dem Speicher von Adresse `addr` gelesen und liegt dann im MBR. Die ALU ist ein Schaltnetz (VL 10): Beide Operanden müssen während der ganzen Rechenzeit an ihren Eingängen anliegen. Das Ergebnis soll aber wieder in A landen. Würde es direkt nach A geschrieben, änderte sich der Operand am Eingang der ALU, während sie noch rechnet. Deshalb wird A vor der Operation in das Hilfsregister Z kopiert; die ALU rechnet mit Z und MBR und schreibt nach A.

Das Hilfsregister Z ist nicht mit dem Auswahlbit $Z$ der ALU aus VL 10 zu verwechseln.

```text @plantUML.png
@startditaa
+---------------------------------+
|  Datenpfadbezogene Komponenten  |
|  c88F                           |
| +-----------------------------+ |
| |        Z-Register           | |
| +-----------------------------+ |
| |                             | |
| |             ALU             | |
| |                             | |
| +-----------+-----------------+ |
|             |     ^             |
|             v     |             |
| +-----------------+-----------+ |
| |              A              | |
| +-----+---------------+-------+ |
|       ^               |         |
|       |               v         |
| +-----+------+  +-----+------+  |
| | SWR        |  | OUT        |  |
| | Schalter   |  | Lampen     |  |
| +------------+  +------------+  |
+---------------------------------+
@endditaa
```

[Simulator des Rechenwerks](https://tubaf-ifi-liascript.github.io/VL_EingebetteteSysteme/programs/rechenwerk/index.html)

### Steuerwerk

Die Kontrolleinheit besteht aus

1. dem Programmzähler (PC, Program Counter, 12 Bit),
2. dem Befehls- oder Instruktionsregister (IR, 16 Bit),
3. dem Run-Flip-Flop (RF): Es entscheidet, ob der Rechner läuft (R) oder angehalten ist (H),
4. dem State-Flip-Flop (SF): Es merkt sich, ob gerade ein Befehl geholt (F, Fetch) oder ausgeführt (E, Execute) wird,
5. dem Automaten, der die sequentielle Kontrolle realisiert (Control Unit).

```text @plantUML.png
@startditaa
+-------------------------------------------------+
| 11                             0                |
| +-------------------------------+               |
| | Program Counter               |               |
| +-------------------------------+               |
|                                                 |
| 15         12 11                             0  |
| +------------+-------------------------------+  |
| | OPCODE     | Operand                       |  |
| +------------+-------------------------------+  |
|       Instruction Register                      |
|                                                 |
| +-----------------+   +-------------+           |
| | Control unit    |   |State FF     |           |
| |                 |   +-------------+           |
| |                 |                             |
| |                 |   +-------------+           |
| |                 |   |Run FF       |           |
| +-----------------+   +-------------+           |
| Kontrolleinheit bezogene Komponenten   c88F     |
+-------------------------------------------------+
@endditaa
```

Der Prozessor lädt einen neuen Befehl aus dem MBR in das Instruktionsregister. Die Control Unit interpretiert den Opcode und startet die Ausführung. Währenddessen zeigt der Programmzähler schon auf den nächsten Befehl. Über den Programmzähler wird also die Reihenfolge der Befehle gesteuert. Das State-Flip-Flop unterscheidet Befehle, die in einer Phase fertig sind (z. B. `HLT`, `JMP`), von solchen, die eine zweite Phase brauchen (z. B. `ADD`).

> [!IMPORTANT] Merke
> Das Steuerwerk ist ein Automat (VL 07). Sein Zustand besteht aus Taktschritt, State-Flip-Flop und Run-Flip-Flop, seine Eingaben sind Opcode und Statusbits, seine Ausgaben die Steuersignale für Register, ALU und Speicher.

### Und jetzt alles zusammen

```text @plantUML.png
@startditaa
+-----------------------------------------------------+  +---------------------------------+
| Speicherbezogene Komponenten                        |  |  Datenpfadbezogene Komponenten  |
| c88F                                                |  |  c88F                           |
| +-----------+                                       |  | +-----------------------------+ |
| |Memory     |                                       |  | |        Z-Register           | |
| |           |<-----------------------+              |  | +-----------------------------+ |
| +-----------+                        |              |  | |                             | |
|     |  ^                             |              |  | |             ALU             | |
| 15  V  |              0   11         |          0   |  | |                             | |
| +------+---------------+ +-----------+-----------+  |  | +-----------+-----------------+ |
| |Memory Buffer Register| |Memory Address Register|  |  |             |     ^             |
| |                      | |                       |  |  |             v     |             |
| +----------------------+ +-----------------------+  |  | +-----------------+-----------+ |
+-----------------------------------------------------+  | |              A              | |
                                                         | +-----+---------------+-------+ |
+-----------------------------------------------------+  |       ^               |         |
| 11                             0                    |  |       |               v         |
| +-------------------------------+                   |  | +-----+------+  +-----+------+  |
| | Program Counter               |                   |  | | SWR        |  | OUT        |  |
| +-------------------------------+                   |  | | Schalter   |  | Lampen     |  |
|                                                     |  | +------------+  +------------+  |
| 15         12 11                             0      |  +---------------------------------+
| +------------+-------------------------------+      |
| | OPCODE     | Operand                       |      |
| +------------+-------------------------------+      |
|       Instruction Register                          |
|                                                     |
| +-----------------+   +-------------+               |
| | Control unit    |   |State FF     |               |
| |                 |   +-------------+               |
| |                 |                                 |
| |                 |   +-------------+               |
| |                 |   |Run FF       |               |
| +-----------------+   +-------------+               |
| Kontrolleinheit bezogene Komponenten          c88F  |
+-----------------------------------------------------+
@endditaa
```

1. Der **Akkumulator** (Register A) ist das einzige allgemeine Register. Alle arithmetischen und logischen Befehle arbeiten auf ihm.
2. Das **Schalterregister** (SWR, Switch Register) besteht aus 16 Schaltern an der Frontplatte. Sie werden von Hand gesetzt, `SWR` liest sie nach A. Ausgegeben wird mit `OUT` über das Ausgaberegister.
3. Der **Programmzähler** wird beim Unterprogrammsprung `JSR` nach A kopiert. Einen Rücksprungbefehl gibt es nicht: Das Unterprogramm muss die Adresse aus A sichern und am Ende selbst zurückspringen. Wie das ohne Stack geht, zeigt Aufgabe 7 der Übung 4. Der ATmega328P löst es mit `call`, `ret` und einem Stack; wie ein Stack funktioniert, recherchieren Sie in derselben Aufgabe.
4. Das **Run-Flip-Flop** wird durch den Befehl `HLT` auf H (Halt) gesetzt. Zurück auf R (Run) setzt es nur ein Knopf an der Frontplatte.

> [!TIP] Ausprobieren
>
> Im folgenden Simulator übernehmen **Sie** die Rolle des Steuerwerks. Jedes kleine Kästchen an einem Pfeil ist ein Steuersignal; der Name daneben ist derselbe wie später im Mikroprogramm.
>
> + `…Out` schaltet ein Register **auf den Bus**, `…In` lässt ein Register den Wert **vom Bus übernehmen**. Mehr ist ein Steuersignal nicht: ein Freigabeeingang an einem Register oder Bustreiber.
> + Ein **Takt** ist der Haken bei „clock“: Beim Setzen (steigende Flanke) übernehmen alle Register mit gesetztem `…In` den Buswert. Danach den Haken wieder entfernen.
> + Ab Adresse `0x010` steht `LDA 0x014`, `ADD 0x015`, `STA 0x016`, `HLT` mit den Daten 11 und 31; der PC steht auf `0x010` (die Speicheranzeige zählt dezimal: Zeile 16).
>
> Holen Sie den ersten Befehl: zuerst $MAR \leftarrow PC$, dann $MBR \leftarrow M[MAR]$ und $PC \leftarrow PC + 1$, dann $IR \leftarrow MBR$. Steht `LDA` im Befehlsregister, ist die Holphase geschafft.

@simulator(computermanuell/index.html#prg=00000000000000000000000000000000000000000000000000000000000000009014b015a0160000000b001f0000&mem=10&pc=10)

[Simulator zum Takten von Hand in eigenem Fenster](https://tubaf-ifi-liascript.github.io/VL_EingebetteteSysteme/programs/computermanuell/index.html#prg=00000000000000000000000000000000000000000000000000000000000000009014b015a0160000000b001f0000&mem=10&pc=10)

**Welche Steuersignale braucht der erste Schritt $MAR \leftarrow PC$?**

[[X]] `pcOut`
[[ ]] `pcIn`
[[X]] `marIn`
[[ ]] `mbrOut`
[[ ]] `memRead`
***************************************************************

Der PC muss seinen Wert auf den Bus legen (`pcOut`), das MAR muss ihn übernehmen (`marIn`), dann ein Takt. Danach: `memRead` und `pcInc` mit einem Takt ($MBR \leftarrow M[MAR]$, $PC \leftarrow PC + 1$), dann `mbrOut` und `irIn` mit einem Takt ($IR \leftarrow MBR$). Signale nach jedem Takt wieder abwählen, sonst wirken sie beim nächsten Takt weiter. Genau diese drei Schritte führt das Mikroprogramm des Simulators als Fetch0 bis Fetch2 aus.

***************************************************************

## Beschreibung der prozessorinternen Vorgänge

Jeder Befehl durchläuft dieselben Schritte. Welche davon nötig sind, hängt vom Befehl ab:

| Schritt                          | Bedeutung                                                                                                     |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| 1. Befehl holen                  | Das Wort an der Adresse im MAR (vorher aus dem PC geladen) aus dem Speicher ins MBR lesen, PC um 1 erhöhen     |
| 2. Befehl dekodieren             | Befehl aus dem MBR ins IR übernehmen, Opcode dekodieren                                                        |
| 3. ggf. Operanden bereitstellen  | Adressfeld des Befehls ins MAR laden ($MAR \leftarrow IR_{11-0}$), Operand aus dem Speicher ins MBR lesen      |
| 4. Befehl ausführen              | Das Steuerwerk setzt die Steuerleitungen, z. B. für die ALU                                                    |
| 5. ggf. Ergebnis speichern       | Bei `STA`: A ins MBR kopieren und an die Adresse im MAR schreiben                                              |

Den Operanden findet das Steuerwerk also über das Adressfeld im Befehlswort, nicht wie in VL 10 im folgenden Speicherwort.

```text @plantUML.png
@startdot
digraph befehlszyklus {
    rankdir=LR;
    node [shape = point ]; qi
    node [shape = Mrecord]
    A [label="{1. Befehl holen}"];
    B [label="{2. Befehl dekodieren}"];
    C [label="{3. Operanden holen}",style=filled,color=".7 .3 1.0"];
    D [label="{4. Ausführen}",style=filled,color=".7 .3 1.0"];
    E [label="{5. Speichern}",style=filled,color=".7 .3 1.0"];

    qi -> A;
    A  -> B;
    B  -> A  [ label = "HLT, NOP, Sprünge,\nSWR, OUT" ];
    B  -> C  [ label = "Operand\nnötig" ];
    B  -> D  [ label = "RAL, NOT" ];
    C  -> D;
    D  -> E  [ label = "STA" ];
    D  -> A;
    E  -> A;
}
@enddot
```

Weiß hinterlegt ist die Holphase (Fetch), farbig die Ausführungsphase (Execute).

**Welche Befehle brauchen nach dem Holen eine zweite Phase (Execute)?**

[[ ]] `JMP addr`
[[X]] `ADD addr`
[[X]] `LDA addr`
[[ ]] `HLT`
[[X]] `RAL`
[[ ]] `SWR`
***************************************************************

`ADD` und `LDA` müssen einen Operanden aus dem Speicher holen; dafür braucht es einen zweiten Speicherzyklus. `RAL` braucht die ALU und den Umweg über Z. `JMP`, `HLT` und `SWR` sind dagegen nach der Holphase fertig: Sie kopieren nur Register oder setzen ein Flip-Flop.

***************************************************************

### Register-Transfer-Sprache

Zur Bearbeitung eines Befehls wie `ADD addr` braucht der Prozessor mehrere Schritte. Wie lässt sich der Daten- und Kontrollfluss zwischen den Komponenten Takt für Takt aufschreiben?

Man beschreibt den Prozessor auf der Register-Transfer-Ebene in zwei Teilen:

1. Die **Strukturbeschreibung** umfasst die vorhandenen Register, die arithmetisch/logischen Einheiten und ihre Verbindungen, also die Bilder oben.
2. Die **Verhaltensbeschreibung** gibt an, welche Daten in welchem Takt zwischen den Komponenten fließen. Die Zustandsdiagramme der Automaten aus VL 07 sind eine Form davon.

Die hier verwendete Register-Transfer-Sprache (RTL, Register Transfer Language) geht auf T. C. Bartee, I. L. Lebow und I. S. Reed zurück: _Theory and Design of Digital Machines_, McGraw-Hill, 1962.

**Grundelemente von RTL**

| Element     | Darstellung        | Bedeutung                                                                                                                  |
| ----------- | ------------------ | -------------------------------------------------------------------------------------------------------------------------- |
| Register    | $R$, $R_{11-0}$    | der Inhalt des Registers $R$; ein Index wählt Bitstellen aus, von der höchsten zur niedrigsten: $R_{11-0}$ sind die Bits 11 bis 0 |
| Transfer    | $A \leftarrow B$   | der Inhalt von B wird nach A kopiert; B bleibt unverändert                                                                 |
| Speicher    | $M[addr]$          | der Inhalt der Speicherzelle mit der Adresse $addr$                                                                        |
| Bedingung   | $B: \ldots$        | der Transfer hinter dem Doppelpunkt wird nur ausgeführt, wenn die Bedingung $B$ gilt                                        |
| Verknüpfung | $B_1 \cdot B_2$    | in Bedingungen: beide Bedingungen müssen gelten (UND), z. B. Taktschritt **und** Befehl                                    |
| mehrere Transfers | $A \leftarrow B, C \leftarrow D$ | durch Komma getrennt: beide im selben Takt                                                              |

> [!IMPORTANT] Merke: Alle Transfers eines Takts geschehen gleichzeitig
> Alle Register übernehmen ihre neuen Werte mit **derselben** Taktflanke (flankengesteuerte Flip-Flops, VL 06). Jede rechte Seite liest deshalb den Wert **vor** dem Takt. $A \leftarrow B, B \leftarrow A$ vertauscht A und B. Und $PC \leftarrow IR_{11-0}, MAR \leftarrow PC$ schreibt den **alten** PC ins MAR, nicht das Sprungziel.

**Beispiele**

| Kategorie              | Beispiel                                          | Bedeutung                                                                                                         |
| ---------------------- | ------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| unbedingte Operationen | $a_{3-0} \leftarrow b_{7-4}$                      | Die Bits 7 bis 4 von Register b werden auf die Bits 3 bis 0 von Register a übertragen.                            |
|                        | $a \leftarrow Sum(a, b)$                          | a wird durch die Summe von a und b ersetzt.                                                                        |
|                        | $a \leftarrow Sum(a, 1)$                          | a wird um 1 erhöht; kurz auch $a \leftarrow a + 1$.                                                                |
|                        | $a \leftarrow M[576]$                             | Das Speicherwort an der Adresse 576 wird nach a übertragen.                                                       |
| bedingte Operationen   | $R = 0: a \leftarrow b$                           | Nur wenn R gleich null ist, wird b nach a übertragen.                                                             |
|                        | $C_7 \cdot HLT: RF \leftarrow H$                  | Im Taktschritt 7 **und** wenn der Befehl `HLT` ist, wird das Run-Flip-Flop auf H (Halt) gesetzt.                   |
|                        | $C_7 \cdot JMP: PC \leftarrow IR_{11-0}$          | Im Taktschritt 7 bei `JMP` wird das Adressfeld des Befehlsregisters in den Programmzähler übertragen.              |

### Abläufe der Befehlsabarbeitung

Jeder Befehl beginnt mit einer **Holphase** (F, Fetch) aus den acht Taktschritten CP1 bis CP8. Die ersten vier sind für alle Befehle gleich: Speicher lesen, warten, PC erhöhen, Befehl ins IR. In CP5 und CP6 arbeitet der Dekodierer.

Einige Befehle brauchen weder einen zweiten Operanden noch die ALU. Sie sind am Ende der Holphase fertig: `HLT`, `NOP`, `SWR`, `OUT` und die Sprünge `JMP`, `JMA` und `JSR`. In ihrem letzten Taktschritt CP8 wird die Adresse des nächsten Befehls ins MAR geladen und so der nächste Speicherzyklus vorbereitet. Bei `HLT`, `NOP`, `SWR` und `OUT` ist das der schon erhöhte PC, bei einem Sprung das Sprungziel aus $IR_{11-0}$.

Alle anderen Befehle setzen in CP8 das State-Flip-Flop auf E (Execute). Braucht der Befehl einen Operanden aus dem Speicher, wird außerdem das Adressfeld $IR_{11-0}$ ins MAR geladen. In der **Ausführungsphase** (E, Execute, blau) folgen wieder acht Taktschritte mit den Rechen-, Lade- und Speicherbefehlen. Am Ende stellt CP8 das State-Flip-Flop zurück auf F und lädt den PC ins MAR.

Holphase, für alle Befehle gleich:

| Taktschritt | Transfer                     |
| ----------- | ---------------------------- |
| CP1         | $MBR \leftarrow M[MAR]$            |
| CP2         | (der Speicher liest)         |
| CP3         | $PC \leftarrow PC + 1$             |
| CP4         | $IR \leftarrow MBR$                |
| CP5, CP6    | (der Dekodierer arbeitet)    |

Ab CP7 hängt alles vom Befehl ab. Die blau markierten Spalten gehören zur Ausführungsphase; in E: CP3 und E: CP4 passiert bei keinem Befehl etwas, sie fehlen deshalb.

<!-- data-type="none" -->
| Befehl | F: CP7 | F: CP8 | <!-- style="background-color: #898AE3;" --> E: CP1 | <!-- style="background-color: #898AE3;" --> E: CP2 | <!-- style="background-color: #898AE3;" --> E: CP5 | <!-- style="background-color: #898AE3;" --> E: CP6 | <!-- style="background-color: #898AE3;" --> E: CP7 | <!-- style="background-color: #898AE3;" --> E: CP8 |
| ------ | ------ | ------ | ------ | ------ | ------ | ------ | ------ | ------ |
| `HLT` 0000 | $RF \leftarrow H$ | $MAR \leftarrow PC$ |  |  |  |  |  |  |
| `JMA` 0001 | $A_{15}=1: PC \leftarrow IR_{11-0}$ | $MAR \leftarrow PC$ |  |  |  |  |  |  |
| `JMP` 0010 | $PC \leftarrow IR_{11-0}$ | $MAR \leftarrow PC$ |  |  |  |  |  |  |
| `JSR` 0011 | $A \leftarrow PC$ | $PC \leftarrow IR_{11-0}, MAR \leftarrow IR_{11-0}$ |  |  |  |  |  |  |
| `SWR` 0100 | $A \leftarrow SWR$ | $MAR \leftarrow PC$ |  |  |  |  |  |  |
| `RAL` 0101 | $Z \leftarrow A$ | $SF \leftarrow E$ |  | $A \leftarrow Z^*$ |  |  |  | $MAR \leftarrow PC, SF \leftarrow F$ |
| `OUT` 0111 | $OUT \leftarrow A$ | $MAR \leftarrow PC$ |  |  |  |  |  |  |
| `NOT` 1000 | $Z \leftarrow A$ | $SF \leftarrow E$ |  | $A \leftarrow \overline{Z}$ |  |  |  | $MAR \leftarrow PC, SF \leftarrow F$ |
| `LDA` 1001 |  | $SF \leftarrow E, MAR \leftarrow IR_{11-0}$ | $MBR \leftarrow M[MAR]$ |  | $A \leftarrow MBR$ |  |  | $MAR \leftarrow PC, SF \leftarrow F$ |
| `STA` 1010 |  | $SF \leftarrow E, MAR \leftarrow IR_{11-0}$ |  |  | $MBR \leftarrow A$ | $M[MAR] \leftarrow MBR$ |  | $MAR \leftarrow PC, SF \leftarrow F$ |
| `ADD` 1011 | $Z \leftarrow A$ | $SF \leftarrow E, MAR \leftarrow IR_{11-0}$ | $MBR \leftarrow M[MAR]$ |  |  |  | $A \leftarrow Sum(MBR, Z)$ | $MAR \leftarrow PC, SF \leftarrow F$ |
| `XOR` 1100 | $Z \leftarrow A$ | $SF \leftarrow E, MAR \leftarrow IR_{11-0}$ | $MBR \leftarrow M[MAR]$ |  |  |  | $A \leftarrow MBR \oplus Z$ | $MAR \leftarrow PC, SF \leftarrow F$ |
| `AND` 1101 | $Z \leftarrow A$ | $SF \leftarrow E, MAR \leftarrow IR_{11-0}$ | $MBR \leftarrow M[MAR]$ |  |  |  | $A \leftarrow MBR \land Z$ | $MAR \leftarrow PC, SF \leftarrow F$ |
| `IOR` 1110 | $Z \leftarrow A$ | $SF \leftarrow E, MAR \leftarrow IR_{11-0}$ | $MBR \leftarrow M[MAR]$ |  |  |  | $A \leftarrow MBR \lor Z$ | $MAR \leftarrow PC, SF \leftarrow F$ |
| `NOP` 1111 |  | $MAR \leftarrow PC$ |  |  |  |  |  |  |

Schreibweise: $Z^*$ ist Z um eine Stelle zyklisch nach links rotiert, $\overline{Z}$ das bitweise Komplement. $\oplus$, $\land$ und $\lor$ sind bitweises XOR, UND und ODER, $Sum$ die Addition. $SWR$ ist das Schalterregister, $OUT$ das Ausgaberegister.

Lesebeispiel `ADD 0x082`: In der Holphase landet der Befehl im IR (CP1–CP4), A wird nach Z gerettet (CP7), und in CP8 geht die Adresse `0x082` ins MAR. In der Ausführungsphase liest der Speicher den Operanden ins MBR (CP1), und in CP7 schreibt die ALU $Z + MBR$ nach A. Zusammen sind das $2 \cdot 8 = 16$ Taktschritte für eine Addition.

**Angenommen, in CP8 von `JSR` stünde $PC \leftarrow IR_{11-0}, MAR \leftarrow PC$. Was passiert?**

[( )] Nichts, beide Schreibweisen bedeuten dasselbe.
[(X)] Das MAR erhält den alten PC. Der nächste Befehl wird hinter `JSR` geholt statt am Anfang des Unterprogramms.
[( )] Das MAR erhält das Sprungziel, aber der PC bleibt unverändert.
***************************************************************

Alle Transfers eines Takts lesen die Werte vor dem Takt. Im MAR stünde also der alte PC, das ist die Rücksprungadresse. Der Prozessor würde den Befehl nach `JSR` ausführen, während der PC schon im Unterprogramm steht. Richtig ist deshalb $MAR \leftarrow IR_{11-0}$, wie in der Tabelle.

***************************************************************

Der folgende Automat zeigt die Holphase und die Befehle, die schon in ihr fertig werden, am Beispiel von `HLT`, `NOP`, `JMP`, `JMA` und `JSR`.

```text @plantUML.png
@startuml
state "Reset" as Reset : PC ← 0\nMAR ← 0
state "Speicher lesen (CP1)" as Fetch1 : MBR ← M[MAR]
state "Warten auf den Speicher (CP2)" as Fetch2
state "PC erhöhen (CP3)" as Fetch3 : PC ← PC + 1
state "Befehl laden (CP4)" as Fetch4 : IR ← MBR
state "Dekodieren (CP5, CP6)" as Fetch56
state decodefork <<choice>>
state "HLT (CP7)" as Hlt : RF ← H
state "nächsten Befehl vorbereiten (CP8)" as Wait : MAR ← PC
state "Sprung (CP7)" as Jmp : PC ← IR_11-0
state jmafork <<choice>>
state "PC sichern (CP7)" as Jsr1 : A ← PC
state "Unterprogramm anspringen (CP8)" as Jsr2 : PC ← IR_11-0\nMAR ← IR_11-0

[*] --> Reset
Reset --> Fetch1
Fetch1 --> Fetch2
Fetch2 --> Fetch3
Fetch3 --> Fetch4
Fetch4 --> Fetch56
Fetch56 --> decodefork
decodefork --> Hlt : HLT
decodefork --> Wait : NOP
decodefork --> Jmp : JMP
decodefork --> jmafork : JMA
jmafork --> Jmp : A_15 = 1
jmafork --> Wait : A_15 = 0
decodefork --> Jsr1 : JSR
Hlt --> Wait
Jmp --> Wait
Wait --> Fetch1
Jsr1 --> Jsr2
Jsr2 --> Fetch1
@enduml
```


## Umsetzung als Schaltnetz / Schaltwerk

```text @plantUML.png
@startditaa
                           Instruction Register
                        +---------+------------+
                        |OPCODE   |            |
                        +-+-+-+-+-+------------+
                         | | | |
                         V V V V
         +-----------------------------------------------------------------+
         |                       1 aus 16 Dekodierer                       |
         |                                                                 |
         +--+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+--+
            |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
            |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
           HLT JMA JMP JSR SWR RAL (-) OUT NOT LDA STA ADD XOR AND IOR NOP
            |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
            V   V   V   V   V   V   V   V   V   V   V   V   V   V   V   V
         +-----------------------------------------------------------------+  Steuersignale:
         |cF41                                                             +---> ALU,
         |                                                                 |     Register Kontrolle,
         |                                                                 +---> Speicher Kontrolle,
Clock--->|             Sequentielles Schaltnetz                            |     ...
         |                                                                 | ...
         |                                                                 |  Flags:
         |                                                                 |<--- Signum, Zero, Overflow, Carry, ...
         +-----------------------------------------------------------------+
@endditaa
```

### Taktvorgabe

Die Kontrolleinheit braucht einen Takt, der die Schritte CP1 bis CP8 nacheinander auslöst. Grundlage für den Zeitablauf sind der Speicherzyklus und der Prozessortakt. Im Modellrechner besteht eine Phase (Fetch oder Execute) aus 8 Taktintervallen. In einer Phase wird ein Befehl entweder vollständig ausgeführt (z. B. `JMP`) oder zur Hälfte, wenn er eine Ausführungsphase braucht (z. B. `ADD`).

Den Takt erzeugen Bausteine aus VL 05 und VL 08: Ein Oszillator treibt einen 3-Bit-Zähler, ein 3-zu-8-Dekoder macht aus dem Zählerstand acht nacheinander aktive Leitungen. Das UND-Gatter vor dem Zähler lässt den Takt nur durch, solange das Run-Flip-Flop auf R steht; `HLT` hält so den ganzen Rechner an.

```text @plantUML.png
@startditaa
                                Dauer einer Phase Fetch/Execute
      RUN/HLT        3 Bit             |<-------------->|
          |          Zähler  +---+
          |  +---+   +---+   |   |     +-+              +-
+-------+ +->|   |   |  Q+-->|   +--> -+ +--------------+   CP1
|       |    | & +-->|T  |   |   |
|  +-+  +--->|   |   |   |   |   |       +-+
|  | |  |    +---+   |---|   |   +--> ---+ +--------------  CP2
| -+ +- |            |  Q+-->|   |
|       |            |   |   |   |          +-+
+-------+            |   |   |   +--> ------+ +-----------  CP3
Oscillator           |---|   |   |
                     |  Q+-->|   |            +-+
                     |   |   |   +--> --------+ +---------  CP4
                     |   |   |   |
                     +---+   |   |              +-+
                             |   +--> ----------+ +-------  CP5
                             |   |
                             |   |                +-+
                             |   +--> ------------+ +-----  CP6
                             |   |
                             |   |                  +-+
                             |   +--> --------------+ +---  CP7
                             |   |
                             |   |                    +-+
                             |   +--> ----------------+ +-  CP8
                             |   |
                             +---+
                           3 zu 8 Decoder
@endditaa
```

**Ein Steuerwerk soll jede Phase in 16 statt 8 Taktschritte teilen. Wie viele Bit braucht der Zähler?**

[[4]]
***************************************************************

$2^4 = 16$: ein 4-Bit-Zähler und ein 4-zu-16-Dekoder. Allgemein braucht man für $n$ Taktschritte $\lceil \log_2 n \rceil$ Bit.

***************************************************************

### Integration der Taktvorgabe in das Steuerwerk

Die folgende Abbildung zeigt den Aufbau der Kontrolleinheit. Die wesentlichen Komponenten sind

1. der 8-Phasen-Taktgenerator,
2. der Befehlsdekoder,
3. die Status-Flip-Flops (Run-Flip-Flop R/H und State-Flip-Flop F/E),
4. das kombinatorische Schaltnetz, das aus Taktschritt, Befehl und Status die Steuersignale erzeugt.

```ascii
                                                       Instruction Register
                                                    +---------+------------+
                                                    |OPCODE   |            |
                                                    +-+-+-+-+-+------------+
                                                     | | | |
                                                     V V V V
                                     +-----------------------------------------------------------------+
                                     |                       1 aus 16 Dekodierer                       |
                                     |                                                                 |
Benutzer                             +--+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+--+
Eingaben    +---+                       |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
   HLT----->| OR|<-----------------+    |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
   RUN----+ +-+-+                  |   HLT JMA JMP JSR SWR RAL (-) OUT NOT LDA STA ADD XOR AND IOR NOP
          |   |                    |    |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
          V   V     Status FF      |    V   V   V   V   V   V   V   V   V   V   V   V   V   V   V   V
        +-------+  +---+ +---+     | ++----------------------------------------------------------------+  Steuersignale:
        | R | H |  | F | | E |<-+  +-+HLT                                                              |
        +-+-----+  ++--+ +-+-+  |    |                                                                 |
          |Run FF   | ^    |    +----+E'                                                               |
          |         | |    +-------->|E                                                                |
          |         | +--------------+F'                                                               |
          |         +--------------->|F                                                                |
          |                          |                                                                 |
          |                  +---+   |cF41                                                             |
          |  +---+   +---+   |   |   |                                                                 |
+-------+ +->|   |   |  Q+-->|   +-->|CP1                                                              +---> ALU,
|       |    | & +-->|T  |   |   |   |                                                                 |     Register Kontrolle,
|  +-+  +--->|   |   |   |   |   +-->|CP2                 Kombinatorisches Schaltnetz                  +---> Speicher Kontrolle,
|  | |  |    +---+   |---|   |   |   |                                                                 |     ...
| -+ +- |            |  Q+-->|   +-->|CP3                                                              | ...
|       |            |   |   |   |   |                                                                 |  Flags:
+-------+            |   |   |   +-->|CP4                                                              |<--- Signum, Zero, Overflow, Carry, ...
Oscillator           |---|   |   |   |                                                                 |
                     |  Q+-->|   +-->|CP5                                                              |
                     |   |   |   |   |                                                                 |
   8-Phasen          |   |   |   +-->|CP6                                                              |
   Taktgeber         +---+   |   |   |                                                                 |
                     3 Bit   |   +-->|CP7                                                              |
                     Zähler  |   |   |                                                                 |
                             |   +-->|CP8                                                              |
                             |   |   |                                                                 |
                             +---+   +-----------------------------------------------------------------+
                      3 zu 8 Decoder
```

### Realisierung der kombinatorischen Logik in der Kontrolleinheit

Jede Zeile der Ablauftabelle wird zu einem UND-Gatter: Taktschritt **und** Befehl **und** Zustand ergeben ein Steuersignal. Das Bild zeigt die Gatter für die Holphase und die Befehle, die in ihr fertig werden.

![Gatter für die Holphase und die Ein-Phasen-Befehle](./images/11_Modell_CPU/EinZyklusBefehle.png)<!-- width="80%" -->

Das Bild stammt aus einer älteren Fassung des Befehlssatzes: `SRJ` ist unser `JSR`, „Init SF ← HLT“ bedeutet $RF \leftarrow H$ (Run-Flip-Flop auf Halt). Die Spalte „NA“ hat in unserem Befehlssatz keine Entsprechung.

`on Bus`: Das Register legt seinen Inhalt auf den Bus (es sendet).
`off Bus`: Das Register übernimmt den Wert vom Bus (es empfängt).

> **Beispiel:** Bei `JMA` und $A_{15} = 1$ wird in CP7 das Adressfeld des Instruktionsregisters in den Programmzähler kopiert. `IR on Bus` heißt: Das IR sendet. `PC off Bus` heißt: Der PC übernimmt den Wert vom Bus.

Viele Befehle brauchen dieselben Signale, z. B. $MAR \leftarrow PC$ in CP8. Fasst man diese Gatter zusammen, sinkt die Zahl der Gatter. Die folgenden Bilder zeigen diese Zusammenfassung Schritt für Schritt.

![kombinatorik1](./images/11_Modell_CPU/kombinatorik1.jpg)<!-- width="20%" -->
![kombinatorik2](./images/11_Modell_CPU/kombinatorik2.jpg)<!-- width="20%" -->
![kombinatorik3](./images/11_Modell_CPU/kombinatorik3.jpg)<!-- width="20%" -->
![kombinatorik4](./images/11_Modell_CPU/kombinatorik4.jpg)<!-- width="20%" -->

## Beschränkungen der aktuellen Lösung

```text @plantUML.png
@startditaa
+----------------------------------+
|c42C                              +------->
|                                  |
|                                  +------->  Kontroll
|                                  |          Signale
|     Kombinatorische Logik        +------->
|                                  |
|                                  +------->
|                                  |
|                                  +------+
+-+-+-+-+---+----------+-----------+      |
  ^ ^ ^ ^   ^          ^Aktueller         |
  | | | |   |          |  Zustand         |
  | | | |   |     +----+-----------+      |
  | | | |   |     |Zustandsspeicher|      |
  | | | |   |     |cC42            |      |
  | | | |   |     | +--+ +--+      |      |
  | | | |   |     | |FF| |FF| ...  |      |
  | | | |   |     | +--+ +--+      |      |
  | | | |   |     +------------+---+      |
  | | | |   |          ^       ^          |
  Opcode    |          |       |          |
        Alu States     |       |          |
                       |       +----------+
                       |      Neuer Zustand
                       |
                     Clock
@endditaa
```

{{0-1}}
| Aspekt                      | Kombinatorische Logik                  |
| --------------------------- | -------------------------------------- |
| Grundlegende Repräsentation | Endlicher Automat                      |
| Fortschaltung der Kontrolle | Expliziter Folgezustand                |
| Logische Repräsentation     | Boolesche Gleichungen                  |
| Implementierungstechnik     | Gatter, Programmierbare Logikbausteine |

{{1-2}}
```text @plantUML.png
@startditaa
         +----------------------------------+
         |c8C2                              +------->
         |                                  |
         |                                  +------->  Kontroll
         |                                  |          Signale
         |     Mikroprogramm Speicher       +------->
         |                                  |
         |                                  +------->
         |                                  |
         |                                  +-------+
         +-+--------------------------------+       |
           ^                    ^Aktuelle Microcode |
           |                    |Instruction Adresse|
           |  +-----------------+-----------+       |
           |  |Adressspeicher               |       |
 Alu States|  |                             |       |
           |  |  +--+ +--+ +--+             |       |
              |  |FF| |FF| |FF|  ...        |       |
              |  +--+ +--+ +--+         cC42|       |
              +-----------------------------+       |
                 ^             ^Folgeadresse        |
                 |             |                    |
                 |  +----------+----------+         |
                 |  |  Adress Generierung |         |
            Clock|  |cFF0                 |         |
                 |  ++-+-+-+------------+-+         |
                     ^ ^ ^ ^            ^           |
                     | | | |            |           |
                     | | | |            |           |
                     Opcodes            +-----------+
                                        Folgezustands
                                          Kontrolle
@endditaa
```

{{1-2}}
| Aspekt                      | Kombinatorische Logik                  | Mikroprogramm     |
| --------------------------- | -------------------------------------- | ----------------- |
| Grundlegende Repräsentation | Endlicher Automat                      | Programm          |
| Fortschaltung der Kontrolle | Expliziter Folgezustand                | Programmzähler    |
| Logische Repräsentation     | Boolesche Gleichungen                  | Wahrheitstabelle  |
| Implementierungstechnik     | Gatter, Programmierbare Logikbausteine | R/W-Speicher, ROM |


## Mikroprogramme

Motivation
----------------------

Realisierung am Beispiel der Implementierung eines `JMA`-Befehls als Mikroprogramm

<!--
style="width: 80%; min-width: 420px; max-width: 720px;"
-->
```ascii
                               |                      |
                               +----------------------+  -+            <-----+
                               |    MBR <- M[MAR]     |   |                  |
                               +----------------------+   |                  |
                               |         NOP          |   |                  |
                               +----------------------+   |> Prolog für      |
                               |    PC <- PC + 1      |   |  alle            |
       +---------+             +----------------------+   |  Mikroprogramme  |
       | OPCODE  | <---------- |      IR <- MBR       |   |                  |
       +---------+             +----------------------+  -+                  |
            |                  |                      |                      |
            v                  +----------------------+                      |
       +---------+             |                      |                      |
       | Adress- |             +----------------------+                      |
       | magie   | ----------> |A15=0: skip next inst.|                      |
       +---------+             +----------------------+                      |
                               |    PC<-IR{11-0}      |                      |
                               +----------------------+                      |
                               |    MAR <- PC         |  --------------------+
                               +----------------------+      Rücksprung
                               |                      |

```

+ Fortlaufende Abarbeitung der Mikroprogramminstruktionen
+ Die externe Quelle der Bedingungen auszuwählen.
+ Einen Indexmechanismus einzuführen, der es erlaubt, eine Adresse aus dem Adressfeld der MIP und externen Adressinformationen zu bilden (bedingte Adressfortschaltung)

### Umsetzung

Das Mikroprogrammwort enthält alle Steuersignale für Register, ALU, Speicher usw., jedes als ein Bit. Steht das Bit auf 1, ist die Steuerleitung aktiv, steht es auf 0, ist sie inaktiv. Dieser erste Teil des Mikroprogrammworts heißt **Steuerwort**. Im Modellrechner hat er 25 Bit (Bit 24 bis 0), eines für jede Spalte im Speicherauszug unten.

```text @plantUML.png
@startditaa
                             Instruction Register
                         +---------+-------------------+
      A_15               | OPCODE  |                   |
        |   |            +---------+-------------------+
        v   v                |
      +------------------+   |
 +----| Adressgenerator  | <-+
 |    |                  | <-------------------------------------------------------------------+
 |    +------------------+                                                                     |
 |                                                                                             |
 |  +--------------------------------------------------------------------------------- --+     |
 |  | Mikroprogrammspeicher                                                              |     |
 |  | +---------------------------------------------+------------------+-------+-------+ |     |
 +->| |cC42                                         |cFF0              |c8C2   |c8C2   | |     |
    | +---------------------------------------------+------------------+-------+-------+ |     |
    | |cC42                                         |cFF0              |c8C2   |c8C2   | |     |
    | +---------------------------------------------+------------------+-------+-------+ |     |
    | |cC42                                         |cFF0              |c8C2   |c8C2   | |     |
    | +---------------------------------------------+------------------+-------+-------+ |     |
    +------------------------------------------------------------------------------------+     |
                              |                                |           |      |            |
     24                       v                      0         v           v      v            |
      +---------------------------------------------+------------------+-------+-------+       |
      |cC42         Mikroinstruktionsregister       |cFF0 Folgeadresse |c8C2 c |c8C2 s |       |
      +---------------------------------------------+------------------+-------+-------+       |
                    Steuersignale                    |                                |        |
                                                     +----------------+---------------+        |
       Mikroinstruktion im Detail                                     +------------------------+
      +------+-------+-------+--------+---------+-------+-----+-----+-------+-----+-----+-------+
      | init | init  | ....  | MBR    | MBR     | ....  | RUN | HLT | ....  | ADD | XOR | ....  |
      | Read | Write |       | on Bus | off Bus |       |     |     |       |     |     |       |
      |cC42  | cC42  | cC42  |cC42    | cC42    |cC42   |cC42 |cC42 |cC42   |cC42 |cC42 |cC42   |
      +------+-------+-------+--------+---------+-------+-----+-----+-------+-----+-----+-------+
@endditaa
```

Das Mikroprogrammwort enthält außer dem Steuerteil noch den Adressteil. Der Adressteil eines Mikroprogrammwortes enthält direkt die Adresse des nächsten Mikroprogrammwortes. Allerdings muss der Modellrechner auch auf Statusinformation der ALU und auf den Inhalt des OPCODE-Feldes des IR reagieren, so dass der Ablauf des Mikroprogramms nicht immer gleich ist.

Für Verzweigungen bekommt das Mikroprogrammwort neben der Folgeadresse zwei Flags:

+ `c` (computed next): Die Folgeadresse wird aus dem Adressfeld der Mikroinstruktion und dem Opcode $IR_{15-12}$ berechnet: Der Opcode wird auf die Adresse addiert. So verzweigt das Mikroprogramm nach dem Holen zum passenden Befehl.
+ `s` (skip next on condition): Geprüft wird das Vorzeichenbit des Akkumulators. Ist $A_{15} = 0$, wird die nächste Mikroinstruktion übersprungen (Folgeadresse + 1). Sonst geht es bei der angegebenen Folgeadresse weiter.

![AdressierungsEinheit](./images/11_Modell_CPU/AdressierungsEinheit.png)<!-- width="60%" -->

### Layout eines Programms im Mikroprogrammspeicher

Und wie sieht das nun konkret aus? Die Adressen 00 bis 04 sind der gemeinsame Prolog, die Holphase. In 04 ist `c` gesetzt: Die Folgeadresse 05 plus Opcode führt für `HLT` (0000) nach 05, für `JMA` (0001) nach 06, für `JMP` (0010) nach 07. Von dort springt jeweils eine Mikroinstruktion zum eigentlichen Mikroprogramm des Befehls.

![AdressierungsEinheit](./images/11_Modell_CPU/MikroprogrammSpeicherAuszug.png)<!-- width="60%" -->

**Welcher Opcode führt nach der Mikroinstruktion 04 zur Mikroadresse 06?**

[( )] `HLT` (0000)
[(X)] `JMA` (0001)
[( )] `JMP` (0010)
***************************************************************

Folgeadresse 05 plus Opcode 1 ergibt 06. In 06 steht nur der Sprung zum Mikroprogramm von `JMA` ab Adresse 35.

***************************************************************

{{1}}
> **Frage:** Welche Vereinfachungsmöglichkeiten sehen Sie?

{{2}}
<section>

![Vereinfachter Speicherauszug](./images/11_Modell_CPU/MikroprogrammSpeicherAuszugII.png)<!-- width="60%" -->

`JMA` und `JMP` enden mit denselben Mikroinstruktionen ($PC \leftarrow IR_{11-0}$, dann $MAR \leftarrow PC$). `JMA` prüft nur vorher $A_{15}$ und springt dann in den Code von `JMP`. Das spart Wörter im Mikroprogrammspeicher.

</section>


### Das Mikroprogramm des Simulators

Der Simulator von Fabian Bär ist mikroprogrammiert. Sein Mikroprogrammspeicher steht im Quelltext in [`controlsignals.js`](https://github.com/TUBAF-IfI-LiaScript/VL_EingebetteteSysteme/blob/master/programs/computer/controlsignals.js): eine Zeile pro Mikroinstruktion, mit den aktiven Steuersignalen, der Folgeadresse `next` und den Flags `c` und `s` wie oben. Der Aufbau ähnelt dem Speicherauszug oben: Die Holphase belegt die Mikroadressen 0 bis 3, in 3 ist `c` gesetzt, und es geht bei $4 + \text{Opcode}$ weiter. Die Unterschiede zum Folienmodell stehen in der Tabelle unten.

Das Mikroprogramm für `ADD` (Opcode 1011, also Mikroadresse $4 + 11 = 15$):

<!-- data-type="none" -->
| Mikroadresse | Name im Simulator | Steuersignale            | Transfer                               | next  |
| ------------ | ----------------- | ------------------------ | -------------------------------------- | ----- |
| 0            | Fetch0            | `pcOut`, `marIn`         | $MAR \leftarrow PC$                    | 1     |
| 1            | Fetch1            | `memRead`, `pcInc`       | $MBR \leftarrow M[MAR], PC \leftarrow PC + 1$ | 2     |
| 2            | Fetch2            | `mbrOut`, `irIn`         | $IR \leftarrow MBR$                    | 3     |
| 3            | Fetch3            | `c`                      | Sprung nach $4 + IR_{15-12}$           | 4     |
| 15           | add1              | `irOut`, `marIn`         | $MAR \leftarrow IR_{11-0}$             | 24    |
| 24           | add2              | `aToZ`, `memRead`        | $Z \leftarrow A, MBR \leftarrow M[MAR]$ | 25    |
| 25           | add3              | `mbrOut`, `aluOp = x+y`, `oToA` | $A \leftarrow Z + MBR$          | 0     |

Im Simulator unten steht das Programm `LDA`, `ADD`, `STA`, `HLT`. Links oben zeigt er den Namen der Mikroinstruktion (z. B. `Fetch0`, `add2`), darunter im Feld „State“ die Mikroadresse **binär**: 15 = `00001111`, 24 = `00011000`, 25 = `00011001`. Die Flags `c` und `s` stehen rechts neben „Adress Magie“. Setzen und entfernen Sie den Haken bei „clock“ von Hand: Jeder Takt führt eine Mikroinstruktion aus. Oder setzen Sie „autoclock“; die Pause ist auf 1 s eingestellt.

@simulator(computer/index.html#prg=9004b005a0060000000b001f0000&mem=0&dt=1000)

**Wie viele Mikroschritte braucht `ADD` im Simulator, vom Holen bis zum Beginn des nächsten Befehls?**

[[7]]
***************************************************************

Vier Schritte Holphase (0 bis 3) und drei Schritte Ausführung (15, 24, 25). Im Modell der Folien davor braucht `ADD` 16 Taktschritte, weil Hol- und Ausführungsphase dort immer 8 Schritte lang sind, auch wenn einige davon nichts tun. Ein Mikroprogramm braucht nur so viele Schritte, wie der Befehl Transfers hat: `NOP` ist im Simulator nach 5 Schritten fertig, `ADD` nach 7.

***************************************************************

Folienmodell und Simulator beschreiben denselben Rechner, setzen ihn aber unterschiedlich um:

<!-- data-type="none" -->
| | Folienmodell (CP1 bis CP8) | Simulator (Mikroprogramm) |
| --- | --- | --- |
| Schritte je Befehl | Hol- und Ausführungsphase je 8 Taktschritte, auch wenn einige nichts tun | eine Mikroinstruktion je Takt, nur so viele wie nötig: `NOP` 5, `ADD` 7 |
| $MAR \leftarrow PC$ | in CP8 des vorigen Befehls | erster Schritt der Holphase (Fetch0) |
| Speicherzugriff | mit Wartetakten (Lese- und Schreibzyklus) | Speicher liefert im selben Takt |
| Prolog im Mikroprogrammspeicher | 5 Worte (00 bis 04), `c` in 04 | 4 Worte (0 bis 3), `c` in 3 |
| Mikroadresse $4 + \text{Opcode}$ | springt nur zum Mikroprogramm des Befehls | führt schon den ersten Schritt aus (`add1`: $MAR \leftarrow IR_{11-0}$) |
| `JMA` | springt in den Code von `JMP` | wiederholt die Signale von `JMP` (`jma3n`) |
| `HLT` | Run-Flip-Flop auf H, der Takt steht | Mikroprogramm kreist in Adresse 4, der Takt läuft weiter |

### Horizontale vs. vertikale Mikroprogrammierung

+ _Wie kann der Mikrocode optimiert werden?_ Zielkonflikt: Hardwarekosten gegen Geschwindigkeit und Flexibilität

+ _Wie kann das Mikrowort verkürzt und der Mikroprogrammspeicher verkleinert werden?_ Zielkonflikt: Wortlänge gegen Dekodierungsaufwand und Flexibilität

+ _Wie erreicht man größtmöglichen Komfort bei der Programmierung?_ Zielkonflikt: Komfort gegen Effizienz und Flexibilität

![AdressierungsEinheit](./images/11_Modell_CPU/vertikaleMikroprogrammierung.png)<!-- width="60%" -->

![AdressierungsEinheit](./images/11_Modell_CPU/horizontaleMikroprogrammierung.png)<!-- width="60%" -->


|          | Horizontale Mikroprogrammierung                                            | Vertikale Mikroprogrammierung                                                                |
|----------|----------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|
| Idee     | Jedes Bit des Mikroinstruktionswortes steuert direkt eine Kontroll-Leitung | Mikroinstruktionswort ist in Felder aufgeteilt, die codierte Steuerinformation enthalten     |
| Vorteil  | maximale Flexibilität, Geschwindigkeit                                     | Kurzes Mikroinstruktionswort, kleiner Mikroprogrammspeicher , übersichtlicher Mikroprogramme |
| Nachteil | sehr langes Mikroinstruktionswort, großer Mikroprogrammspeicher            | Zusätzliche Dekodierungshardware, Flexibilität, Geschwindigkeit                              |

### Diskussion

Ausgangspunkt der Mikroprogrammierung:

1. Mächtige Maschinenbefehle unterstützen den Programmierer.
2. Leichte Änderbarkeit der Maschinenbefehle ist notwendig, um die Fortentwicklung des Befehlssatzes und Spezialanwendungen zu unterstützen.
3. Mikroprogramme können leichter entworfen werden als Logik.
4. Eine komplexe Operation als Mikroprogramm ist schneller als dieselbe Operation als Folge von Maschinenbefehlen. Erstens nutzt sie die Parallelität der Hardware: Mehrere Steuerleitungen sind gleichzeitig aktiv.
5. Zweitens ist der Mikroprogrammspeicher schneller als der Speicher für Maschinenprogramme.

Gegenargument: Jeder Befehl braucht mehrere Mikroschritte, und das Lesen des Mikroprogrammspeichers kostet Zeit. Prozessoren mit kleinem, einfachem Befehlssatz (RISC) wie der ATmega328P verzichten deshalb auf Mikroprogramme und haben ein festverdrahtetes Steuerwerk. Große x86-Prozessoren nutzen beides: einfache Befehle festverdrahtet, komplexe als Mikrocode, der sich sogar per Update ändern lässt.

**Welche Aussage trifft auf vertikale Mikroprogrammierung zu?**

[( )] Jedes Bit des Mikroworts steuert direkt eine Leitung.
[(X)] Das Mikrowort ist kürzer, braucht aber zusätzliche Dekoder.
[( )] Sie ist immer schneller als horizontale Mikroprogrammierung.
***************************************************************

Bei vertikaler Mikroprogrammierung sind Steuerinformationen in Feldern codiert, z. B. 3 Bit für 8 ALU-Operationen statt 8 einzelner Bits. Das spart Speicher, kostet aber Dekoder und damit Zeit. Horizontal steuert jedes Bit direkt eine Leitung.

***************************************************************

## Und im ATmega328P?

    --{{0}}--
Der Modellrechner braucht für eine Addition 16 Taktschritte. Der Controller auf dem Arduino Uno schafft eine Addition in einem Takt. Woran liegt das? Drei Entscheidungen machen den Unterschied, und alle drei kennen Sie jetzt.

| Modellrechner                                              | ATmega328P                                                                                          |
| ---------------------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| ein Akkumulator A, zweiter Operand direkt aus dem Speicher (`ADD addr`) | 32 Register `r0` bis `r31`; Rechenbefehle verknüpfen nur Register (`add r24, r22`). Der Speicher wird nur mit eigenen Befehlen gelesen und geschrieben (`lds`, `sts`): **Load/Store-Architektur** |
| keine Konstante im Befehl, `EINS` liegt im Speicher        | Direktoperand im Befehlswort: `adiw r24, 1`                                                          |
| Befehle und Daten im selben Speicher (Von Neumann)         | Harvard: Befehle aus dem Flash, Daten aus dem SRAM, über getrennte Busse (VL 10)                     |
| Fetch und Execute nacheinander, je 8 Taktschritte          | Holen des nächsten Befehls **während** der aktuelle ausgeführt wird: zweistufige Pipeline           |
| 16-Bit-Befehlswort: 4 Bit Opcode, 12 Bit Adresse           | 16-Bit-Befehlswort, z. B. `add r24, r22` = `0000 1111 1000 0110`: Opcode und zwei 5-Bit-Registernummern |
| Steuerwerk festverdrahtet oder mikroprogrammiert           | festverdrahtet; die meisten Befehle brauchen einen Takt                                              |
| `JSR` legt die Rücksprungadresse in A ab                   | `call` legt sie auf einen Stack, `ret` holt sie zurück (Übung 4, Aufgabe 7)                         |
| Eingabe nur über die Schalter an der Frontplatte (`SWR`)   | Eingänge sind Pins: `in r24, PINB` liest acht Pins; ob neue Daten da sind, prüft das Programm selbst (Polling) oder ein Interrupt meldet es (VL 14) |

Was ein Compiler für den ATmega328P aus unserem C-Fragment macht, zeigt `avr-gcc -Os` (`var` ist hier eine globale Variable vom Typ `int16_t`, `PORTB` das Ausgaberegister von Port B):

| Modellrechner | ATmega328P                              | Bemerkung                                                                     |
| ------------- | --------------------------------------- | ----------------------------------------------------------------------------- |
| `LDA VAR`     | `lds r24, var`<br>`lds r25, var+1`      | 16 Bit in zwei 8-Bit-Registern                                                 |
| `JMA IF`      | `sbrs r25, 7`<br>`rjmp ende`            | Bit 7 des oberen Bytes ist das Vorzeichen; ist es gesetzt, wird der Sprung übersprungen |
| `ADD EINS`    | `adiw r24, 1`                           | die 1 steht im Befehl                                                         |
| `STA VAR`     | `sts var+1, r25`<br>`sts var, r24`      |                                                                               |
| `OUT`         | `out 0x05, r24`                         | `0x05` ist die I/O-Adresse von `PORTB` (Datenadresse `0x25`, VL 10)           |
| `HLT`         | `ret`                                   | zurück zum Aufrufer; ein Controller hält nie an                               |

Die Struktur ist dieselbe: laden, Vorzeichen prüfen, bedingt springen, rechnen, speichern, ausgeben.

**Warum braucht der ATmega328P für `add r24, r22` keinen Speicherzugriff auf Daten?**

[( )] Weil er keinen Datenspeicher hat.
[(X)] Weil beide Operanden in Registern liegen; Rechenbefehle greifen bei einer Load/Store-Architektur nie auf den Speicher zu.
[( )] Weil das Ergebnis nicht gespeichert wird.
***************************************************************

Der Modellrechner holt den zweiten Operanden bei jedem `ADD` aus dem Speicher und braucht dafür eine eigene Phase. Beim AVR stehen beide Operanden in Registern. Der Zugriff auf den Speicher ist in eigene Befehle (`lds`, `sts`) ausgelagert, die man nur braucht, wenn die Register nicht reichen. Mit 32 Registern ist das selten.

***************************************************************

## Ausblick: Pipeline

    --{{0}}--
Die Ablauftabelle zeigt, dass Holphase und Ausführungsphase verschiedene Teile des Rechners benutzen. Warum also warten, bis ein Befehl fertig ist, bevor der nächste geholt wird?

Im Modellrechner läuft ein Befehl nach dem anderen durch Fetch und Execute. Während ein Befehl ausgeführt wird, steht der Weg zum Befehlsspeicher still. Eine **Pipeline** holt den nächsten Befehl schon, während der aktuelle noch ausgeführt wird, wie ein Fließband:

<!--
style="width: 70%; min-width: 420px; max-width: 640px;"
-->
```ascii
Ohne Pipeline (Modellrechner)

  Phase        1       2       3       4       5       6
           +-------+-------+
  Befehl 1 | Fetch |Execute|
           +-------+-------+-------+-------+
  Befehl 2                 | Fetch |Execute|
                           +-------+-------+-------+-------+
  Befehl 3                                 | Fetch |Execute|
                                           +-------+-------+

Mit zweistufiger Pipeline (ATmega328P)

  Takt         1       2       3       4
           +-------+-------+
  Befehl 1 | Fetch |Execute|
           +-------+-------+-------+
  Befehl 2         | Fetch |Execute|
                   +-------+-------+-------+
  Befehl 3                 | Fetch |Execute|
                           +-------+-------+
```

Jeder Befehl braucht weiterhin zwei Schritte, aber in jedem Takt wird ein Befehl fertig. Dafür müssen zwei Bedingungen erfüllt sein:

1. **Getrennte Wege zu Befehlen und Daten.** Holen und Ausführen greifen gleichzeitig auf den Speicher zu. Das gelingt ohne Konflikt mit der Harvard-Architektur aus VL 10.
2. **Jede Stufe in einem Takt.** Das geht mit Registeroperanden und einem festverdrahteten Steuerwerk, nicht mit einem Operanden aus dem langsamen Speicher und acht Mikroschritten.

Schwierig wird es bei Sprüngen: Der schon geholte Befehl hinter einem Sprung ist der falsche und muss verworfen werden. Deshalb braucht ein ausgeführter Sprung beim ATmega328P zwei Takte statt einem. Große Prozessoren haben Pipelines mit 10 bis 20 Stufen und sagen Sprünge vorher (Sprungvorhersage), damit die Pipeline selten leerläuft.

**Ein Programm aus 100 Befehlen ohne Sprünge läuft durch eine zweistufige Pipeline. Wie viele Takte dauert es ungefähr?**

[( )] 200
[(X)] 101
[( )] 50
***************************************************************

Der erste Befehl braucht 2 Takte, danach wird in jedem Takt ein weiterer fertig: $2 + 99 = 101$ Takte statt $2 \cdot 100 = 200$. Die Pipeline verdoppelt den Durchsatz, nicht die Geschwindigkeit eines einzelnen Befehls.

***************************************************************

## Was Sie heute mitnehmen

    --{{0}}--
Diese Punkte fassen zusammen, wie der Modellrechner einen Befehl nach dem anderen holt und ausführt, wie sein Steuerwerk gebaut werden kann und warum ein echter Controller schneller ist. Wenn Sie die Fragen darunter beantworten und einen Befehl Takt für Takt verfolgen können, haben Sie das Handwerkszeug, um im Januar den Befehlssatz des ATmega328P zu lesen.

+ **Das Wortformat bestimmt den Befehlssatz:** Der Modellrechner arbeitet mit 16-Bit-Worten für Befehle und Daten. Vier Bit codieren den Opcode, zwölf Bit die Adresse. Jedes zusätzliche Opcode-Bit halbiert den adressierbaren Speicher.
+ **Ein Register, viel Speicher:** Der **Akkumulator** A ist das einzige allgemeine Register, der zweite Operand kommt aus dem Speicher. Konstanten und Variablen liegen im Speicher. Was nicht als Befehl existiert, etwa ein Rechtsshift um mehrere Stellen, muss ein Programm nachbilden.
+ **Der Befehlszyklus** läuft über **Programmzähler**, **MAR**, **MBR** und **Instruktionsregister**: Befehl holen, Programmzähler erhöhen, dekodieren und, falls nötig, in einer Ausführungsphase fortsetzen. Die **Register-Transfer-Sprache** beschreibt jeden Taktschritt; alle Transfers eines Takts geschehen gleichzeitig.
+ **Das Steuerwerk als Schaltwerk** besteht aus einem 8-Phasen-Taktgenerator, dem Befehlsdekoder, Status-Flip-Flops und einem Schaltnetz, das die Steuersignale erzeugt.
+ **Mikroprogrammierung** ersetzt dieses Schaltnetz durch einen Speicher: Jedes Mikroprogrammwort enthält die Steuersignale und die Folgeadresse. **Horizontal** steuert jedes Bit direkt eine Leitung, **vertikal** sind die Steuerinformationen in Feldern codiert.
+ **Der ATmega328P** ist schneller, weil er Register statt Speicheroperanden verwendet (Load/Store), Befehle und Daten trennt (Harvard) und den nächsten Befehl holt, während der aktuelle läuft (**Pipeline**).

**Prüfen Sie sich:**

+ Welcher Trade-off besteht zwischen der Wortbreite einer CPU und der Breite des Opcodes?
+ Was legt der Befehlssatz des Modellrechners fest, und wie übersetzen Sie eine einfache Verzweigung aus C in seine Befehle?
+ Welche Register gehören zum Programmiermodell des Modellrechners, und welche Register braucht er zusätzlich, um Befehle aus dem Speicher zu laden?
+ Beschreiben Sie die Vorgänge in der Fetch- und der Execute-Phase für den Befehl `ADD addr` in Register-Transfer-Sprache.
+ Aus welchen Komponenten besteht das Steuerwerk, wenn es als Schaltwerk umgesetzt wird, und wozu dient das State-Flip-Flop?
+ Worin unterscheiden sich festverdrahtete und mikroprogrammierte Steuerwerke, und welche Vor- und Nachteile haben horizontale und vertikale Mikroprogrammierung?
+ Warum braucht eine Pipeline getrennte Wege zu Befehlen und Daten, und was passiert bei einem Sprung?

## Hausaufgaben

Bis Weihnachten gibt es kein Übungsblatt mehr zu dieser Vorlesung. Teil A prüfen Sie direkt hier, Teil B ist zum Knobeln über die Feiertage; Aufgabe 5 können Sie direkt hier ausführen.

**Teil A – mit Selbstkontrolle**

**Aufgabe 1:** Welcher Befehl steht im Speicherwort `1010 0000 1000 0011`?

[( )] `LDA 0x083`
[(X)] `STA 0x083`
[( )] `ADD 0x083`
[( )] `STA 0x831`
***************************************************************

Die oberen 4 Bit `1010` sind der Opcode von `STA`, die unteren 12 Bit `0000 1000 0011` die Adresse `0x083`.

***************************************************************

**Aufgabe 2:** Wie viele Taktschritte (CP) braucht der Modellrechner für `LDA addr`, vom Holen bis zum nächsten Befehl?

[[16]]
***************************************************************

`LDA` braucht die Holphase (8 Taktschritte) und eine Ausführungsphase (8 Taktschritte), in der der Operand aus dem Speicher gelesen und nach A kopiert wird ($A \leftarrow MBR$ in CP5).

***************************************************************

**Aufgabe 3:** In welchem Taktschritt der Holphase wird bei `JMP` der Programmzähler überschrieben, und welchen Wert hat er davor?

[( )] in CP3, davor die Adresse des `JMP`-Befehls
[(X)] in CP7, davor die Adresse des Befehls hinter `JMP`
[( )] in CP8, davor das Sprungziel
***************************************************************

In CP3 wird der PC für alle Befehle um 1 erhöht und zeigt dann auf den Befehl hinter `JMP`. In CP7 überschreibt $PC \leftarrow IR_{11-0}$ ihn mit dem Sprungziel, und in CP8 kommt das Ziel ins MAR. Den erhöhten PC nutzt `JSR` als Rücksprungadresse.

***************************************************************

**Teil B – zum Knobeln**

**Aufgabe 4: Subtraktion**

1. Schreiben Sie ein Programm für den Modellrechner, das $M[\texttt{0x080}] - M[\texttt{0x081}]$ berechnet und das Ergebnis an `0x082` ablegt. Tipp: $x - y = x + \overline{y} + 1$ (VL 09).
2. Ein neuer Befehl `SUB addr` soll $A \leftarrow A - M[addr]$ in einem Befehl ausführen. Er bekommt den freien Opcode 0110. Beschreiben Sie Holphase und Ausführungsphase in Register-Transfer-Sprache wie bei `ADD`. Welche Operation muss die ALU dafür zusätzlich können? (Diese Teilaufgabe ist auf Papier; der Simulator kennt `SUB` nicht.)

**Aufgabe 5: Summe der Zahlen 0 bis 9**

Schreiben Sie ein Programm, das die Zahlen 0 bis 9 an die Adressen `0x090` bis `0x099` schreibt und anschließend ihre Summe bildet. Schreiben Sie es direkt in das Feld unten und führen Sie es aus.

Tipp: Der Modellrechner kennt keine Adresse in einem Register (indirekte Adressierung). Um nacheinander an `0x090`, `0x091`, … zu schreiben, muss das Programm seinen eigenen `STA`-Befehl ändern: das Befehlswort laden, 1 addieren und zurückschreiben. Befehle sind auch nur Daten (VL 10). Das letzte Beispiel unter [Beispiele](https://tubaf-ifi-liascript.github.io/VL_EingebetteteSysteme/programs/assembler/beispiele.html) zeigt die Technik. Die Schleife beenden Sie wie beim Rechtsshift: einen Zähler herunterzählen und mit `JMA` aussteigen, sobald er negativ wird. Der Speicherausschnitt des Simulators beginnt bei `0x090` (Zeile 144).

```asm
@ Ihr Programm
0:     JMP START
0x010:
START: HLT
@ Daten
0x080:
NULL:  0
EINS:  1
```
@assembler.mit(090,100)

## Nächste Vorlesung

Am **Mittwoch, 06.01.**, schließen wir den Modellrechner ab und gehen zum echten Rechner über: Mikroprogramme, der Vergleich mit dem ATmega328P und die Pipeline führen direkt zum ATmega328P auf dem Arduino Uno. Dort lernen wir Mikroprozessor und Mikrocontroller zu unterscheiden und sehen uns Speicher, Taktgenerator und Reset an. Damit sind Sie für die erste praktische Übung ab 11.01. vorbereitet, in der Sie den Uno in Betrieb nehmen.

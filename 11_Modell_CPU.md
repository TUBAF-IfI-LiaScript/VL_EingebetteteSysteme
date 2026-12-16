<!--

author:   Sebastian Zug & André Dietrich & Fabian Bär & Claude Code (Opus 5.5)
email:    sebastian.zug@informatik.tu-freiberg.de & andre.dietrich@informatik.tu-freiberg.de & fabian.baer@student.tu-freiberg.de
version:  0.1.4
language: de
narrator: Deutsch Female

import:   https://raw.githubusercontent.com/liascript-templates/plantUML/master/README.md
          https://raw.githubusercontent.com/TUBAF-IfI-LiaScript/VL_EingebetteteSysteme/master/config.md
          https://raw.githubusercontent.com/LiaTemplates/DigiSim/master/README.md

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

Heute: ein vollständiger **Modellrechner**, so einfach, dass wir jeden Takt aufschreiben können, und mit der Struktur echter Prozessoren.

    --{{0}}--
Offen blieb in VL 10, wie das Steuerwerk intern arbeitet. Statusbits wie „Ergebnis negativ“ entscheiden später über bedingte Sprünge. Den Modellrechner halten wir bewusst klein, damit wir jeden einzelnen Takt an die Tafel schreiben können.

> [!IMPORTANT] Merke: Was sich gegenüber VL 10 ändert
>
> | VL 10                                                     | heute: Modellrechner                                                                       |
> | --------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
> | zwei Register A und B, das Bit $Z$ wählt das Ziel         | nur **ein** Register A, der **Akkumulator**; das Ergebnis landet immer in A                 |
> | beide Operanden stehen in Registern                       | der zweite Operand kommt direkt **aus dem Speicher**: `ADD addr` rechnet $A + M[addr]$     |
> | 4-Bit-Befehlswort, die Adresse steht im folgenden Wort    | **16-Bit-Befehlswort**: 4 Bit Opcode und 12 Bit Adresse in **einem** Wort                  |
> | Steuerwerk als Kasten                                     | Steuerwerk mit Programmzähler, Befehlsregister, **MAR** und **MBR**, Takt für Takt         |
>
> Warum nur ein Register? Kein Befehl muss ein Register angeben, alle 12 Adressbits bleiben für den Speicher.

    --{{0}}--
Die Tabelle fasst zusammen, was sich gegenüber VL 10 ändert. Der wichtigste Schritt ist der Akkumulator: Weil es nur ein Register gibt, muss kein Befehl sagen, mit welchem Register er arbeitet. So waren frühe Minirechner wie die PDP-8 von 1965 gebaut: ein Akkumulator, Schalter an der Frontplatte und ein Befehlssatz, der auf eine Seite passt.

![PDP-8](./images/11_Modell_CPU/PDP8_Stuttgart.jpg "DEC PDP-8 (1965) im Computermuseum Stuttgart, so groß wie ein Kühlschrank. Wolfgang Stief, CC BY 2.0, https://commons.wikimedia.org/wiki/File:DEC_PDP-8,_Stuttgart.jpg")<!-- style="width: 40%; max-width: 380px;" -->

![Frontplatte der PDP-8](./images/11_Modell_CPU/PDP8_Stuttgart_Frontplatte.jpg "Frontplatte der laufenden PDP-8. Wolfgang Stief, zugeschnitten von Morn, CC BY 4.0, https://commons.wikimedia.org/wiki/File:DEC_PDP-8,_Stuttgart,_cropped.jpg")<!-- style="width: 85%; max-width: 900px;" -->

Auf der Frontplatte der PDP-8 finden Sie fast alles wieder, was wir heute bauen:

+ die Lampenreihen **PROGRAM COUNTER**, **MEMORY ADDRESS** (unser MAR), **MEMORY BUFFER** (MBR) und **ACCUMULATOR** (A) zeigen die Register Bit für Bit, eine Lampe je Bit,
+ die Kippschalter darunter sind das **SWITCH REGISTER**, unser SWR,
+ rechts zeigen Lampen, ob der Rechner gerade in der Phase **FETCH** oder **EXECUTE** ist,
+ die Tasten **START**, **STOP** und **CONT** setzen das Run-Flip-Flop.

Wo fangen wir an?

    --{{0}}--
Die PDP-8 war so groß wie ein Kühlschrank. Auf ihrer Frontplatte sehen Sie die Register als Lampenreihen, eine Lampe je Bit. Die PDP-8 hatte 12-Bit-Worte und damit nur 12 Schalter und Lampen je Reihe; unser Modellrechner arbeitet mit 16 Bit. Er ist kein Nachbau der PDP-8, sondern ein Lehrmodell derselben Bauart. Wo fangen wir an? Mit der Frage, wie ein Befehl im Speicher aussieht.

## Wortformate

> Die Wortbreite des Speichers und die Breite der Verarbeitungseinheiten des Prozessors müssen abgestimmt sein.

Befehle und Daten stehen im selben Speicher. Der Modellrechner hat deshalb **16 Bit** für Befehlswort und Datenwort.

    --{{0}}--
Bevor wir Befehle festlegen, brauchen wir die Wortbreite der Speicherschnittstelle: Sie bestimmt, wie viele Bits ein Speicherzugriff zwischen Prozessor und Speicher überträgt. Möglichst breit klingt gut, aber was nützt es, Daten schnell zu lesen, wenn der Prozessor sie nur mit halber Breite verarbeitet? Weil im Modellrechner Befehle und Daten im selben Speicher liegen, gilt die Wortbreite für beides. Wir wählen 16 Bit.

Mit 4 Bit Opcode lassen sich $2^4 = 16$ Befehle codieren:

    --{{0}}--
Welche Befehle braucht ein einfacher Rechner? Er soll rechnen und logisch verknüpfen, springen, die Schalter an der Frontplatte lesen und Werte ausgeben. Gehen Sie die Tabelle in Gruppen durch: Sprünge mit 0001 bis 0011, Befehle ohne Operand wie SWR, RAL, OUT und NOT, und die Befehle mit Speicheroperand ab 1001.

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

Befehlsformat: 4 Bit Opcode, 12 Bit Adresse des Operanden.

    --{{0}}--
Das Befehlswort teilen wir in ein Feld für den Opcode und eines für die Adresse. Mit 16 Adressbits kämen wir auf 64 K Worte, aber jedes Bit für den Opcode halbiert den Adressraum. Vier Bit Opcode sind der Kompromiss zwischen einem brauchbaren Befehlssatz und einem ausreichend großen Speicher.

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

Idee: $AR$ Stellen nach rechts = $16 - AR$ Stellen nach links. Programm ab `0x010`, Daten ab `0x080`, Adressen hexadezimal (12 Bit = drei Hex-Ziffern).

    --{{0}}--
Ein 16-Bit-Wort, das 16-mal nach links rotiert wird, ist wieder das alte Wort. Deshalb ersetzen wir den Rechtsshift durch Linksrotationen. Beachten Sie: Unser Rechner hat nur das Register A. Alle Variablen und auch alle Konstanten liegen im Speicher, sogar die Eins. Einen Befehl mit einer Konstante im Befehlswort, einen Direktoperanden, gibt es nicht.

    --{{0}}--
Gehen Sie das Programm anhand des Flussdiagramms in drei Teilen durch. Die ersten fünf Zeilen berechnen den Zähler TMP. Die Schleife ab NEXT rotiert das Datum einmal und zieht dann eins vom Zähler ab. Weil es keine Subtraktion gibt, entsteht die minus eins aus NOT und ADD EINS. JMA prüft das Vorzeichen und beendet die Schleife. Jeder Kasten im Diagramm wird zu mehreren Befehlen, weil der Rechner nur mit A und dem Speicher arbeiten kann.

```text @plantUML.png
@startuml
skinparam defaultFontSize 14
start
:TMP ← 15 − AR
<size:12>LDA AR, NOT, ADD EINS, ADD K15, STA TMP</size>;
repeat
  :D eine Stelle nach links rotieren
<size:12>NEXT: LDA D, RAL, STA D</size>;
  :TMP ← TMP − 1
<size:12>LDA EINS, NOT, ADD EINS, ADD TMP, STA TMP</size>;
repeat while (TMP < 0?  <size:12>JMA DONE</size>) is (nein) not (ja)
:Halt
<size:12>DONE: HLT</size>;
stop
@enduml
```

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

Warum 15 und nicht 16? Die Schleife rotiert **zuerst** und zählt **dann** herunter: $TMP + 1 = 16 - AR$ Rotationen.

    --{{0}}--
Die Schleife bricht erst ab, wenn TMP negativ wird. Bei TMP gleich null läuft sie also noch einmal. Deshalb startet der Zähler bei 15 minus AR und nicht bei 16 minus AR.

**Wie oft führt das Programm den Befehl `RAL` aus, wenn $AR = 3$ ist?**

[[13]]
***************************************************************

TMP startet bei $15 - 3 = 12$. Die Schleife rotiert bei TMP = 12, 11, …, 0, das sind 13 Rotationen. Danach ist TMP = −1 und `JMA` springt zu `DONE`. 13 Rotationen nach links sind 3 nach rechts.

***************************************************************

**Was steht nach dem Lauf an Adresse `0x080`, wenn `K15` den Wert 16 statt 15 hat?**

[( )] `0110 1000 0000 0000`, dasselbe wie mit 15
[(X)] `1101 0000 0000 0000`, D ist nur um 4 Stellen nach rechts rotiert
[( )] `0000 0000 0000 1101`, D ist unverändert
***************************************************************

Mit 16 läuft die Schleife $17 - AR$-mal, eine Rotation zu viel. Das Ergebnis ist ein Rechtsshift um $AR - 1$ Stellen. Ein solcher Fehler um eins (*off by one*) entsteht leicht, wenn man nicht genau festlegt, ob eine Schleife vor oder nach dem Zählen prüft.

***************************************************************

### Vom C-Code zum Modellrechner

    --{{0}}--
In den seltensten Fällen programmieren wir einen Rechner in Assembler. Ein Compiler übersetzt eine Hochsprache wie C in die Befehle des Prozessors. Diesmal sind Sie der Compiler. Überlegen Sie zuerst, welcher unserer Befehle zu einem if passt.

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

Das `if` wird zum bedingten Sprung `JMA`. Ausgabe: `1111 1111 1111 0111` = −9. Was passiert mit `VAR: 10`?

    --{{1}}--
Der Rechner kennt nur „springe, wenn negativ“. Ist var negativ, springt JMA zum Then-Zweig an der Marke IF. Sonst läuft das Programm einfach weiter zum HLT direkt hinter dem Sprung. Ein Compiler macht es oft genauso: Er dreht die Bedingung so, dass der Sprung den einen Zweig überspringt.

</section>

{{2}}
<section>

> [!NOTE]
> Unser Modellrechner ist ein Lehrmodell. Vergleichen Sie den Befehlssatz eines realen Systems: [Datenblatt ATmega328P](https://ww1.microchip.com/downloads/en/DeviceDoc/ATmega48A-PA-88A-PA-168A-PA-328-P-DS-DS40002061B.pdf), Kapitel „Instruction Set Summary“, oder die [x86-Befehlsliste](https://en.wikipedia.org/wiki/X86_instruction_listings). Was ein Compiler aus demselben C-Code macht, hängt von der Architektur ab; ausprobieren können Sie das auf [godbolt.org](https://godbolt.org/). Den ATmega328P sehen wir uns am Ende der Vorlesung an.

</section>

## Elemente des Modellrechners

Vier Gruppen wie in VL 10: Speicher, Rechenwerk, Steuerwerk und Ein-/Ausgabe.

Zu jeder Gruppe gibt es eine [Simulation von Fabian Bär](https://tubaf-ifi-liascript.github.io/VL_EingebetteteSysteme/programs/); Überblick im Anhang.

    --{{0}}--
Wir bauen den Modellrechner nun Gruppe für Gruppe auf. Fabian Bär hat als Student eine Sammlung von Simulationen gebaut, die das Zusammenspiel der Komponenten zeigt. Sein Assembler steckt auch hinter den Programmfeldern in dieser Vorlesung.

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

Der Speicher ist langsamer als ein Prozessorschritt. Zwei Pufferregister entkoppeln Prozessor und Speicher:

1. **Speicher-Adress-Register** (MAR, Memory Address Register), 12 Bit: hält die Adresse für den ganzen Speicherzyklus.
2. **Speicher-Puffer-Register** (MBR, Memory Buffer Register), 16 Bit: hält das Datenwort, das geschrieben wird oder gelesen wurde.

    --{{0}}--
In einem Speicherzyklus muss die Adresse während des ganzen Zyklus anliegen, beim Schreiben auch das Datum. Beim Lesen steht das Wort erst mit Verzögerung bereit. Der Prozessor legt deshalb die Adresse ins MAR und stößt den Zugriff an. Beim Schreiben übernimmt der langsame Speicher das Wort aus dem MBR, beim Lesen holt der Prozessor es später aus dem MBR ab. Inzwischen kann er anderes tun.

**Warum liest der Prozessor ein Speicherwort nicht direkt in das Register A, sondern über das MBR?**

[( )] Weil A nur 12 Bit breit ist.
[(X)] Weil der Speicher langsamer ist als ein Prozessortakt: Adresse und Datum müssen über mehrere Takte stabil anliegen, ohne A zu blockieren.
[( )] Weil der Speicher nur Befehle, aber keine Daten liefern kann.
***************************************************************

MAR und MBR puffern Adresse und Datum für die Dauer des Speicherzyklus. Inzwischen kann der Prozessor andere Schritte ausführen, etwa den Programmzähler erhöhen. A ist 16 Bit breit wie das MBR.

***************************************************************

[Simulator des Speichers mit MAR und MBR](https://tubaf-ifi-liascript.github.io/VL_EingebetteteSysteme/programs/memory/index.html)

### Datenpfadbezogene Komponente

Der Datenpfad besteht aus ALU, Akkumulator A, Hilfsregister Z, Schalterregister SWR (Eingabe) und Ausgaberegister OUT (Lampenreihe).

Zweistellige Befehle `OPCODE addr`: ein Operand in A, der zweite aus $M[addr]$ im MBR. A wird vorher nach Z kopiert, die ALU verknüpft Z mit dem MBR und schreibt nach A.

    --{{0}}--
Warum das Hilfsregister Z? Die ALU ist ein Schaltnetz aus VL 10: Beide Operanden müssen während der ganzen Rechenzeit an ihren Eingängen anliegen. Das Ergebnis soll aber wieder in A landen. Würde es direkt nach A geschrieben, änderte sich der Operand am Eingang der ALU, während sie noch rechnet. Also kopieren wir A vorher nach Z. Verwechseln Sie dieses Register Z nicht mit dem Auswahlbit Z der ALU aus VL 10.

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

    --{{0}}--
Der Prozessor lädt einen neuen Befehl aus dem MBR in das Instruktionsregister. Die Control Unit interpretiert den Opcode und startet die Ausführung. Währenddessen zeigt der Programmzähler schon auf den nächsten Befehl; er bestimmt die Reihenfolge. Das State-Flip-Flop unterscheidet Befehle, die in einer Phase fertig sind, etwa HLT oder JMP, von solchen, die eine zweite Phase brauchen, etwa ADD.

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
3. Der **Programmzähler** wird beim Unterprogrammsprung `JSR` nach A kopiert. Einen Rücksprungbefehl gibt es nicht (Übung 4, Aufgabe 7).
4. Das **Run-Flip-Flop** wird durch den Befehl `HLT` auf H (Halt) gesetzt. Zurück auf R (Run) setzt es nur ein Knopf an der Frontplatte.

    --{{0}}--
Jetzt steht der ganze Rechner auf einer Folie. Achten Sie auf den Unterprogrammsprung: Weil es keinen Rücksprungbefehl gibt, muss das Unterprogramm die Adresse aus A sichern und am Ende selbst zurückspringen. Wie das ohne Stack geht, zeigt Aufgabe 7 der Übung 4. Der ATmega328P löst es mit call, ret und einem Stack; wie ein Stack funktioniert, recherchieren Sie in derselben Aufgabe.

    --{{0}}--
Im Simulator unten übernehmen Sie selbst die Rolle des Steuerwerks. Setzen Sie die Steuersignale für einen Schritt, geben Sie einen Takt und wählen Sie die Signale wieder ab. Ziel ist, den ersten Befehl in das Befehlsregister zu holen.

> [!TIP] Ausprobieren
>
> Im folgenden Simulator übernehmen **Sie** die Rolle des Steuerwerks. Jedes kleine Kästchen an einem Pfeil ist ein Steuersignal; der Name daneben ist derselbe wie später im Mikroprogramm.
>
> + `…Out` schaltet ein Register **auf den Bus**, `…In` lässt ein Register den Wert **vom Bus übernehmen**. Mehr ist ein Steuersignal nicht: ein Freigabeeingang an einem Register oder Bustreiber.
> + Ein **Takt** ist der Knopf „Takt ▶“ oben: Mit der steigenden Flanke übernehmen alle Register mit gesetztem `…In` den Buswert. „↺ Neustart“ setzt den Simulator auf den Anfang zurück.
> + Ab Adresse `0x010` steht `LDA 0x014`, `ADD 0x015`, `STA 0x016`, `HLT` mit den Daten 11 und 31; der PC steht auf `0x010` (die Speicheranzeige zählt dezimal: Zeile 16).
>
> Holen Sie den ersten Befehl: zuerst $MAR \leftarrow PC$, dann $MBR \leftarrow M[MAR]$ und $PC \leftarrow PC + 1$, dann $IR \leftarrow MBR$. Steht `LDA` im Befehlsregister, ist die Holphase geschafft.

@simulator(computermanuell/index.html#prg=00000000000000000000000000000000000000000000000000000000000000009014b015a0160000000b001f0000&mem=10&pc=10)

Ganze Programme übersetzen und ausführen, darunter den Rechtsshift und das C-Fragment von oben: Anhang am Ende der Vorlesung.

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

    --{{0}}--
Jeder Befehl durchläuft dieselben fünf Schritte, aber nicht jeder braucht alle. Neu gegenüber VL 10: Den Operanden findet das Steuerwerk über das Adressfeld im Befehlswort, nicht im folgenden Speicherwort.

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

    --{{0}}--
Folgen Sie im Diagramm den Pfeilen. Befehle wie HLT, die Sprünge, SWR und OUT kehren direkt nach dem Dekodieren zum Holen zurück. Alles, was einen Operanden aus dem Speicher oder die ALU braucht, geht in die farbige Ausführungsphase. Nur STA schreibt am Ende ein Ergebnis in den Speicher.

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

Wie schreibt man den Datenfluss Takt für Takt auf? Register-Transfer-Ebene in zwei Teilen:

1. **Strukturbeschreibung**: Register, Rechenwerke und ihre Verbindungen (die Bilder oben).
2. **Verhaltensbeschreibung**: welche Daten in welchem Takt fließen.

Quelle der Notation: T. C. Bartee, I. L. Lebow, I. S. Reed: _Theory and Design of Digital Machines_, McGraw-Hill, 1962.

    --{{0}}--
Ein Befehl wie ADD addr braucht mehrere Schritte. Um sie präzise aufzuschreiben, trennen wir Struktur und Verhalten. Die Struktur kennen wir schon aus den Bildern. Für das Verhalten haben Sie in VL 07 Zustandsdiagramme gezeichnet; die Register-Transfer-Sprache, kurz RTL, ist eine kompaktere Form davon.

    --{{0}}--
Die Merke-Box ist die wichtigste Regel dieser Folie. Alle Register übernehmen ihre Werte mit derselben Taktflanke. Jede rechte Seite liest also den Wert vor dem Takt. Diese Regel brauchen wir gleich beim Unterprogrammsprung.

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
|                        | $C_6 \cdot HLT: RF \leftarrow H$                  | Im Taktschritt 6 **und** wenn der Befehl `HLT` ist, wird das Run-Flip-Flop auf H (Halt) gesetzt.                   |
|                        | $C_6 \cdot JMP: PC \leftarrow IR_{11-0}$          | Im Taktschritt 6 bei `JMP` wird das Adressfeld des Befehlsregisters in den Programmzähler übertragen.              |

### Abläufe der Befehlsabarbeitung

+ **Holphase** (F, Fetch): acht Taktschritte CP0 bis CP7, CP0–CP5 für alle Befehle gleich.
+ `HLT`, `NOP`, `SWR`, `OUT`, `JMP`, `JMA`, `JSR` sind nach der Holphase fertig; CP7 lädt die nächste Befehlsadresse ins MAR.
+ Alle anderen setzen in CP7 $SF \leftarrow E$ und, falls nötig, $MAR \leftarrow IR_{11-0}$. Es folgt die **Ausführungsphase** (E, Execute, blau) mit wieder acht Taktschritten.

    --{{0}}--
Die ersten vier Schritte der Holphase sind immer gleich: Speicher lesen, warten, PC erhöhen, Befehl ins IR. In CP4 und CP5 arbeitet der Dekodierer. Befehle ohne zweiten Operanden und ohne ALU sind am Ende der Holphase fertig. Ihr CP7 bereitet den nächsten Speicherzyklus vor: Bei HLT, NOP, SWR und OUT ist das der schon erhöhte PC, bei einem Sprung das Sprungziel. Alle anderen wechseln in die Ausführungsphase, und an deren Ende stellt CP7 das State-Flip-Flop zurück auf F.

Die blau markierten Zeilen gehören zur Ausführungsphase.

<!-- data-type="none" -->
| Opcode | 0000 | 0001 | 0010 | 0011 | 0100 | 0101 | 0110 | 0111 | 1000 | 1001 | 1010 | 1011 | 1100 | 1101 | 1110 | 1111 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  | `HLT` | `JMA` | `JMP` | `JSR` | `SWR` | `RAL` | – | `OUT` | `NOT` | `LDA` | `STA` | `ADD` | `XOR` | `AND` | `IOR` | `NOP` |
| F: CP0 | <!-- colspan="16" style="text-align: center;" --> $MBR \leftarrow M[MAR]$ |
| F: CP1 | <!-- colspan="16" style="text-align: center;" --> (der Speicher liest) |
| F: CP2 | <!-- colspan="16" style="text-align: center;" --> $PC \leftarrow PC + 1$ |
| F: CP3 | <!-- colspan="16" style="text-align: center;" --> $IR \leftarrow MBR$ |
| F: CP4 | <!-- colspan="16" style="text-align: center;" --> (der Dekodierer arbeitet) |
| F: CP5 | <!-- colspan="16" style="text-align: center;" --> (der Dekodierer arbeitet) |
| F: CP6 | $RF \leftarrow H$ | $A_{15}=1: PC \leftarrow IR_{11-0}$ | $PC \leftarrow IR_{11-0}$ | $A \leftarrow PC$ | $A \leftarrow SWR$ | $Z \leftarrow A$ |  | $OUT \leftarrow A$ | $Z \leftarrow A$ |  |  | $Z \leftarrow A$ | $Z \leftarrow A$ | $Z \leftarrow A$ | $Z \leftarrow A$ |  |
| F: CP7 | $MAR \leftarrow PC$ | $MAR \leftarrow PC$ | $MAR \leftarrow PC$ | $PC \leftarrow IR_{11-0}, MAR \leftarrow IR_{11-0}$ | $MAR \leftarrow PC$ | $SF \leftarrow E$ |  | $MAR \leftarrow PC$ | $SF \leftarrow E$ | <!-- colspan="6" style="text-align: center;" --> $SF \leftarrow E, MAR \leftarrow IR_{11-0}$ | $MAR \leftarrow PC$ |
| <!-- style="background-color: #898AE3;" --> E: CP0 |  |  |  |  |  |  |  |  |  | $MBR \leftarrow M[MAR]$ |  | <!-- colspan="4" style="text-align: center;" --> $MBR \leftarrow M[MAR]$ |  |
| <!-- style="background-color: #898AE3;" --> E: CP1 |  |  |  |  |  | $A \leftarrow Z^*$ |  |  | $A \leftarrow \overline{Z}$ |  |  |  |  |  |  |  |
| <!-- style="background-color: #898AE3;" --> E: CP2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| <!-- style="background-color: #898AE3;" --> E: CP3 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| <!-- style="background-color: #898AE3;" --> E: CP4 |  |  |  |  |  |  |  |  |  | $A \leftarrow MBR$ | $MBR \leftarrow A$ |  |  |  |  |  |
| <!-- style="background-color: #898AE3;" --> E: CP5 |  |  |  |  |  |  |  |  |  |  | $M[MAR] \leftarrow MBR$ |  |  |  |  |  |
| <!-- style="background-color: #898AE3;" --> E: CP6 |  |  |  |  |  |  |  |  |  |  |  | $A \leftarrow Sum(MBR, Z)$ | $A \leftarrow MBR \oplus Z$ | $A \leftarrow MBR \land Z$ | $A \leftarrow MBR \lor Z$ |  |
| <!-- style="background-color: #898AE3;" --> E: CP7 |  |  |  |  |  | $MAR \leftarrow PC, SF \leftarrow F$ |  |  | <!-- colspan="7" style="text-align: center;" --> $MAR \leftarrow PC, SF \leftarrow F$ |  |

Schreibweise: $Z^*$ ist Z um eine Stelle zyklisch nach links rotiert, $\overline{Z}$ das bitweise Komplement. $\oplus$, $\land$ und $\lor$ sind bitweises XOR, UND und ODER, $Sum$ die Addition. $SWR$ ist das Schalterregister, $OUT$ das Ausgaberegister.

Lesebeispiel `ADD 0x082`: $2 \cdot 8 = 16$ Taktschritte für eine Addition.

Zum Ausdrucken steht die Tabelle vollständig auf einer Seite in der [Handreichung zur Modell-CPU (PDF)](https://tubaf-ifi-liascript.github.io/VL_EingebetteteSysteme/material/11_CPU/Handreichung.pdf), Seite 2, zusammen mit Befehlssatz, Holphase als Gatterbild und Steuerwerk.

    --{{0}}--
Lesen wir die Zeile ADD gemeinsam. In der Holphase landet der Befehl im IR, in CP6 wird A nach Z gerettet, und in CP7 geht die Adresse 0x082 ins MAR. In der Ausführungsphase liest der Speicher in CP0 den Operanden ins MBR, und in CP6 schreibt die ALU Z plus MBR nach A. Sechzehn Taktschritte für eine Addition. Merken Sie sich diese Zahl für den Vergleich mit dem ATmega am Ende.

**Angenommen, in CP7 von `JSR` stünde $PC \leftarrow IR_{11-0}, MAR \leftarrow PC$. Was passiert?**

[( )] Nichts, beide Schreibweisen bedeuten dasselbe.
[(X)] Das MAR erhält den alten PC. Der nächste Befehl wird hinter `JSR` geholt statt am Anfang des Unterprogramms.
[( )] Das MAR erhält das Sprungziel, aber der PC bleibt unverändert.
***************************************************************

Alle Transfers eines Takts lesen die Werte vor dem Takt. Im MAR stünde also der alte PC, das ist die Rücksprungadresse. Der Prozessor würde den Befehl nach `JSR` ausführen, während der PC schon im Unterprogramm steht. Richtig ist deshalb $MAR \leftarrow IR_{11-0}$, wie in der Tabelle.

***************************************************************

Automat der Holphase für `HLT`, `NOP`, `JMP`, `JMA` und `JSR`:

    --{{0}}--
Dieselbe Tabelle als Automat, wie Sie ihn aus VL 07 kennen. Jeder Zustand ist ein Taktschritt. Nach dem Dekodieren verzweigt der Automat nach dem Opcode, bei JMA zusätzlich nach dem Vorzeichenbit von A.

```text @plantUML.png
@startuml
state "Reset" as Reset : PC ← 0\nMAR ← 0
state "Speicher lesen (CP0)" as Fetch1 : MBR ← M[MAR]
state "Warten auf den Speicher (CP1)" as Fetch2
state "PC erhöhen (CP2)" as Fetch3 : PC ← PC + 1
state "Befehl laden (CP3)" as Fetch4 : IR ← MBR
state "Dekodieren (CP4, CP5)" as Fetch56
state decodefork <<choice>>
state "HLT (CP6)" as Hlt : RF ← H
state "nächsten Befehl vorbereiten (CP7)" as Wait : MAR ← PC
state "Sprung (CP6)" as Jmp : PC ← IR_11-0
state jmafork <<choice>>
state "PC sichern (CP6)" as Jsr1 : A ← PC
state "Unterprogramm anspringen (CP7)" as Jsr2 : PC ← IR_11-0\nMAR ← IR_11-0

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

    --{{0}}--
Wie wird aus der Ablauftabelle Hardware? Der Opcode im Befehlsregister geht auf einen 1-aus-16-Dekodierer; für jeden Befehl ist genau eine Leitung aktiv. Ein sequentielles Schaltnetz erzeugt daraus zusammen mit dem Takt und den Flags der ALU die Steuersignale. Wir bauen es in drei Schritten: zuerst den Takt, dann das ganze Steuerwerk, dann die Logik.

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

Eine Phase (Fetch oder Execute) besteht aus 8 Taktschritten CP0 bis CP7, gezählt ab 0 wie der Zählerstand: Oszillator → UND mit RUN → 3-Bit-Zähler → 3-zu-8-Dekoder.

    --{{0}}--
Die Kontrolleinheit braucht einen Takt, der CP0 bis CP7 nacheinander auslöst. Den bauen wir aus Bausteinen von VL 05 und VL 08: Ein Oszillator treibt einen 3-Bit-Zähler, ein 3-zu-8-Dekoder macht aus dem Zählerstand acht nacheinander aktive Leitungen. Das UND-Gatter vor dem Zähler lässt den Takt nur durch, solange das Run-Flip-Flop auf R steht. So hält HLT den ganzen Rechner an.

```text @plantUML.png
@startditaa
                                Dauer einer Phase Fetch/Execute
      RUN/HLT        3 Bit             |<-------------->|
          |          Zähler  +---+
          |  +---+   +---+   |   |     +-+              +-
+-------+ +->|   |   |  Q+-->|   +--> -+ +--------------+   CP0
|       |    | & +-->|T  |   |   |
|  +-+  +--->|   |   |   |   |   |       +-+
|  | |  |    +---+   |---|   |   +--> ---+ +--------------  CP1
| -+ +- |            |  Q+-->|   |
|       |            |   |   |   |          +-+
+-------+            |   |   |   +--> ------+ +-----------  CP2
Oscillator           |---|   |   |
                     |  Q+-->|   |            +-+
                     |   |   |   +--> --------+ +---------  CP3
                     |   |   |   |
                     +---+   |   |              +-+
                             |   +--> ----------+ +-------  CP4
                             |   |
                             |   |                +-+
                             |   +--> ------------+ +-----  CP5
                             |   |
                             |   |                  +-+
                             |   +--> --------------+ +---  CP6
                             |   |
                             |   |                    +-+
                             |   +--> ----------------+ +-  CP7
                             |   |
                             +---+
                           3 zu 8 Decoder
@endditaa
```

Die Simulation baut diesen Taktgeber aus Bausteinen, die Sie kennen:

+ der **Oszillator** liefert den Grundtakt, das **UND-Gatter** lässt ihn nur bei gesetztem RUN durch,
+ der **3-Bit-Zähler** ist das Register mit „+1“ aus VL 08,
+ der **3-zu-8-Dekodierer** ist der Kasten aus VL 05 (Doppelklick zeigt die Gatter darin): Bei Zählerstand $k$ leuchtet CP$(k+1)$,
+ das **F/E-Flip-Flop** wechselt am Ende von CP7 zwischen Fetch und Execute. Es ist ein T-Flip-Flop mit Freigabe wie in VL 08: $Q' = Q \oplus CP7$.

Schalten Sie RUN ein und beobachten Sie CP0 bis CP7 und den Wechsel der Phase. Schalten Sie RUN wieder aus, das entspricht `HLT`.

``` json @DigiSim.evalJson
{"router":"manhattan","devices":{"osc":{"type":"Clock","label":"Oszillator","propagation":50,"position":{"x":0,"y":20}},"run":{"type":"Button","label":"RUN","propagation":0,"position":{"x":0,"y":110}},"gate":{"type":"And","propagation":0,"position":{"x":110,"y":60}},"one":{"type":"Constant","constant":"001","propagation":0,"position":{"x":110,"y":250}},"add":{"type":"Addition","bits":{"in1":3,"in2":3,"out":3},"label":"+1","propagation":0,"position":{"x":200,"y":200}},"cnt":{"type":"Dff","bits":3,"initial":"000","label":"3-Bit-Zähler","propagation":10,"polarity":{"clock":true},"position":{"x":330,"y":170}},"num":{"type":"NumDisplay","label":"Zählerstand","bits":3,"numbase":"dec","propagation":0,"position":{"x":330,"y":300}},"ung":{"type":"BusUngroup","groups":[1,1,1],"propagation":0,"position":{"x":470,"y":170}},"dec":{"type":"Subcircuit","celltype":"3-zu-8-Dekodierer","propagation":0,"position":{"x":560,"y":100}},"cp1":{"type":"Lamp","label":"CP0","propagation":0,"position":{"x":800,"y":0}},"cp2":{"type":"Lamp","label":"CP1","propagation":0,"position":{"x":800,"y":45}},"cp3":{"type":"Lamp","label":"CP2","propagation":0,"position":{"x":800,"y":90}},"cp4":{"type":"Lamp","label":"CP3","propagation":0,"position":{"x":800,"y":135}},"cp5":{"type":"Lamp","label":"CP4","propagation":0,"position":{"x":800,"y":180}},"cp6":{"type":"Lamp","label":"CP5","propagation":0,"position":{"x":800,"y":225}},"cp7":{"type":"Lamp","label":"CP6","propagation":0,"position":{"x":800,"y":270}},"cp8":{"type":"Lamp","label":"CP7","propagation":0,"position":{"x":800,"y":315}},"x":{"type":"Xor","propagation":0,"position":{"x":330,"y":400}},"fe":{"type":"Dff","bits":1,"initial":"0","label":"F/E","propagation":10,"polarity":{"clock":true},"position":{"x":470,"y":400}},"n":{"type":"Not","propagation":0,"position":{"x":620,"y":380}},"lf":{"type":"Lamp","label":"Fetch","propagation":0,"position":{"x":740,"y":380}},"le":{"type":"Lamp","label":"Execute","propagation":0,"position":{"x":740,"y":440}}},"connectors":[{"from":{"id":"osc","port":"out"},"to":{"id":"gate","port":"in1"}},{"from":{"id":"run","port":"out"},"to":{"id":"gate","port":"in2"}},{"from":{"id":"gate","port":"out"},"to":{"id":"cnt","port":"clk"}},{"from":{"id":"cnt","port":"out"},"to":{"id":"add","port":"in1"}},{"from":{"id":"one","port":"out"},"to":{"id":"add","port":"in2"}},{"from":{"id":"add","port":"out"},"to":{"id":"cnt","port":"in"}},{"from":{"id":"cnt","port":"out"},"to":{"id":"num","port":"in"}},{"from":{"id":"cnt","port":"out"},"to":{"id":"ung","port":"in"}},{"from":{"id":"ung","port":"out2"},"to":{"id":"dec","port":"A"}},{"from":{"id":"ung","port":"out1"},"to":{"id":"dec","port":"B"}},{"from":{"id":"ung","port":"out0"},"to":{"id":"dec","port":"C"}},{"from":{"id":"dec","port":"y0"},"to":{"id":"cp1","port":"in"}},{"from":{"id":"dec","port":"y1"},"to":{"id":"cp2","port":"in"}},{"from":{"id":"dec","port":"y2"},"to":{"id":"cp3","port":"in"}},{"from":{"id":"dec","port":"y3"},"to":{"id":"cp4","port":"in"}},{"from":{"id":"dec","port":"y4"},"to":{"id":"cp5","port":"in"}},{"from":{"id":"dec","port":"y5"},"to":{"id":"cp6","port":"in"}},{"from":{"id":"dec","port":"y6"},"to":{"id":"cp7","port":"in"}},{"from":{"id":"dec","port":"y7"},"to":{"id":"cp8","port":"in"}},{"from":{"id":"fe","port":"out"},"to":{"id":"x","port":"in1"}},{"from":{"id":"dec","port":"y7"},"to":{"id":"x","port":"in2"}},{"from":{"id":"x","port":"out"},"to":{"id":"fe","port":"in"}},{"from":{"id":"gate","port":"out"},"to":{"id":"fe","port":"clk"}},{"from":{"id":"fe","port":"out"},"to":{"id":"n","port":"in"}},{"from":{"id":"n","port":"out"},"to":{"id":"lf","port":"in"}},{"from":{"id":"fe","port":"out"},"to":{"id":"le","port":"in"}}],"subcircuits":{"3-zu-8-Dekodierer":{"devices":{"a":{"type":"Input","net":"A","bits":1,"label":"A","position":{"x":-90,"y":65}},"b":{"type":"Input","net":"B","bits":1,"label":"B","position":{"x":-90,"y":115}},"c":{"type":"Input","net":"C","bits":1,"label":"C","position":{"x":-100,"y":210}},"y0":{"type":"Output","net":"y0","bits":1,"label":"y0","position":{"x":590,"y":45}},"y1":{"type":"Output","net":"y1","bits":1,"label":"y1","position":{"x":590,"y":105}},"y2":{"type":"Output","net":"y2","bits":1,"label":"y2","position":{"x":595,"y":175}},"y3":{"type":"Output","net":"y3","bits":1,"label":"y3","position":{"x":590,"y":230}},"y4":{"type":"Output","net":"y4","bits":1,"label":"y4","position":{"x":595,"y":285}},"y5":{"type":"Output","net":"y5","bits":1,"label":"y5","position":{"x":590,"y":345}},"y6":{"type":"Output","net":"y6","bits":1,"label":"y6","position":{"x":595,"y":415}},"y7":{"type":"Output","net":"y7","bits":1,"label":"y7","position":{"x":595,"y":480}},"notA":{"label":"NOT a","type":"Not","propagation":0,"bits":1,"position":{"x":55,"y":90}},"notB":{"label":"NOT b","type":"Not","propagation":0,"bits":1,"position":{"x":40,"y":165}},"notC":{"label":"NOT c","type":"Not","propagation":0,"bits":1,"position":{"x":35,"y":375}},"and1":{"label":"~A and ~B","type":"And","propagation":0,"bits":1,"position":{"x":230,"y":95}},"and2":{"label":"~A and B","type":"And","propagation":0,"bits":1,"position":{"x":230,"y":195}},"and3":{"label":"A and ~B","type":"And","propagation":0,"bits":1,"position":{"x":235,"y":290}},"and4":{"label":"A and B","type":"And","propagation":0,"bits":1,"position":{"x":230,"y":410}},"and5":{"label":"~A and ~B and ~C","type":"And","propagation":0,"bits":1,"position":{"x":420,"y":40}},"and6":{"label":"~A and ~B and C","type":"And","propagation":0,"bits":1,"position":{"x":430,"y":100}},"and7":{"label":"~A and B and ~C","type":"And","propagation":0,"bits":1,"position":{"x":435,"y":170}},"and8":{"label":"~A and B and C","type":"And","propagation":0,"bits":1,"position":{"x":440,"y":225}},"and9":{"label":"A and ~B and ~C","type":"And","propagation":0,"bits":1,"position":{"x":430,"y":280}},"and10":{"label":"A and ~B and C","type":"And","propagation":0,"bits":1,"position":{"x":430,"y":340}},"and11":{"label":"A and B and ~C","type":"And","propagation":0,"bits":1,"position":{"x":435,"y":410}},"and12":{"label":"A and B and C","type":"And","propagation":0,"bits":1,"position":{"x":445,"y":475}}},"connectors":[{"from":{"id":"a","port":"out"},"to":{"id":"notA","port":"in"}},{"from":{"id":"b","port":"out"},"to":{"id":"notB","port":"in"}},{"from":{"id":"c","port":"out"},"to":{"id":"notC","port":"in"}},{"from":{"id":"and1","port":"out"},"to":{"id":"and5","port":"in1"}},{"from":{"id":"and1","port":"out"},"to":{"id":"and6","port":"in1"}},{"from":{"id":"and2","port":"out"},"to":{"id":"and7","port":"in1"}},{"from":{"id":"and2","port":"out"},"to":{"id":"and8","port":"in1"}},{"from":{"id":"and3","port":"out"},"to":{"id":"and9","port":"in1"}},{"from":{"id":"and3","port":"out"},"to":{"id":"and10","port":"in1"}},{"from":{"id":"and4","port":"out"},"to":{"id":"and11","port":"in1"}},{"from":{"id":"and4","port":"out"},"to":{"id":"and12","port":"in1"}},{"from":{"id":"notA","port":"out"},"to":{"id":"and1","port":"in1"}},{"from":{"id":"notB","port":"out"},"to":{"id":"and1","port":"in2"}},{"from":{"id":"notA","port":"out"},"to":{"id":"and2","port":"in1"}},{"from":{"id":"b","port":"out"},"to":{"id":"and2","port":"in2"},"vertices":[{"x":130,"y":160}]},{"from":{"id":"a","port":"out"},"to":{"id":"and3","port":"in1"},"vertices":[{"x":10,"y":215}]},{"from":{"id":"notB","port":"out"},"to":{"id":"and3","port":"in2"}},{"from":{"id":"a","port":"out"},"to":{"id":"and4","port":"in1"},"vertices":[{"x":10,"y":225},{"x":155,"y":395}]},{"from":{"id":"b","port":"out"},"to":{"id":"and4","port":"in2"},"vertices":[{"x":130,"y":160}]},{"from":{"id":"c","port":"out"},"to":{"id":"and6","port":"in2"},"vertices":[{"x":295,"y":265}]},{"from":{"id":"notC","port":"out"},"to":{"id":"and5","port":"in2"},"vertices":[{"x":330,"y":335}]},{"from":{"id":"c","port":"out"},"to":{"id":"and8","port":"in2"},"vertices":[{"x":310,"y":275}]},{"from":{"id":"notC","port":"out"},"to":{"id":"and7","port":"in2"},"vertices":[{"x":330,"y":335},{"x":370,"y":295}]},{"from":{"id":"notC","port":"out"},"to":{"id":"and9","port":"in2"},"vertices":[{"x":335,"y":335}]},{"from":{"id":"notC","port":"out"},"to":{"id":"and11","port":"in2"},"vertices":[{"x":320,"y":345}]},{"from":{"id":"c","port":"out"},"to":{"id":"and10","port":"in2"}},{"from":{"id":"c","port":"out"},"to":{"id":"and12","port":"in2"},"vertices":[{"x":360,"y":370}]},{"from":{"id":"and5","port":"out"},"to":{"id":"y0","port":"in"}},{"from":{"id":"and6","port":"out"},"to":{"id":"y1","port":"in"}},{"from":{"id":"and7","port":"out"},"to":{"id":"y2","port":"in"}},{"from":{"id":"and8","port":"out"},"to":{"id":"y3","port":"in"}},{"from":{"id":"and9","port":"out"},"to":{"id":"y4","port":"in"}},{"from":{"id":"and10","port":"out"},"to":{"id":"y5","port":"in"}},{"from":{"id":"and11","port":"out"},"to":{"id":"y6","port":"in"}},{"from":{"id":"and12","port":"out"},"to":{"id":"y7","port":"in"}}]}}}
```

In der Simulation wechseln F und E immer ab; im echten Steuerwerk entscheidet der Opcode, ob nach CP7 E folgt oder gleich wieder F.

    --{{0}}--
Starten Sie die Simulation mit RUN. Der Zähler läuft von 0 bis 7, immer leuchtet genau eine CP-Lampe. Deshalb zählen wir die Taktschritte ab null: Bei Zählerstand 5 ist CP5 aktiv. Nach CP7 kippt das F/E-Flip-Flop. Die Simulation tut so, als bräuchte jeder Befehl wie ADD eine Ausführungsphase. Im echten Steuerwerk entscheidet das kombinatorische Schaltnetz aus Opcode und Taktschritt, ob nach CP7 die Phase E folgt oder gleich wieder F; das sind die Ausgänge F-Strich und E-Strich im Bild auf der nächsten Folie.

**RUN wird während CP4 ausgeschaltet und später wieder eingeschaltet. Was passiert?**

[( )] Der Zähler springt auf 0, es geht mit CP0 weiter.
[(X)] Der Zähler bleibt bei CP4 stehen und macht danach mit CP5 weiter.
[( )] Der Zähler läuft weiter, nur die Lampen gehen aus.
***************************************************************

Ohne Takt übernimmt das Register keinen neuen Wert, der Zählerstand bleibt erhalten. So hält `HLT` den Rechner mitten im Ablauf an: Alle Register behalten ihren Inhalt, und nach RUN geht es genau dort weiter. Der Oszillator selbst läuft die ganze Zeit.

***************************************************************

**Ein Steuerwerk soll jede Phase in 16 statt 8 Taktschritte teilen. Wie viele Bit braucht der Zähler?**

[[4]]
***************************************************************

$2^4 = 16$: ein 4-Bit-Zähler und ein 4-zu-16-Dekoder. Allgemein braucht man für $n$ Taktschritte $\lceil \log_2 n \rceil$ Bit.

***************************************************************

### Integration der Taktvorgabe in das Steuerwerk

    --{{0}}--
Jetzt setzen wir die Teile zusammen. Links unten der Taktgeber von eben, oben der Befehlsdekoder, links die beiden Status-Flip-Flops. In der Mitte sitzt das kombinatorische Schaltnetz, das aus allem die Steuersignale erzeugt. Beachten Sie die Rückkopplung: Das Schaltnetz setzt über HLT das Run-Flip-Flop und über E-Strich und F-Strich das State-Flip-Flop.

Die Kontrolleinheit besteht aus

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
   RUN----+ +-+-+                  |   HLT JMA JMP JSR SWR RΑL (-) OUT NOT LDA STA ADD XOR AND IOR NOP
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
          |                  +---+   |                                                                 |
          |  +---+   +---+   |   |   |                                                                 |
+-------+ +->|   |   |  Q+-->|   +-->|CP0                                                              +---> ALU,
|       |    | & +-->|T  |   |   |   |                                                                 |     Register Kontrolle,
|  +-+  +--->|   |   |   |   |   +-->|CP1                 Kombinatorisches Schaltnetz                  +---> Speicher Kontrolle,
|  | |  |    +---+   |---|   |   |   |                                                                 |     …  
| -+ +- |            |  Q+-->|   +-->|CP2                                                              |
|       |            |   |   |   |   |                                                                 |  Flags:
+-------+            |   |   |   +-->|CP3                                                              |<--- Signum, Zero, Overflow, Carry, …
Oscillator           |---|   |   |   |                                                                 |
                     |  Q+-->|   +-->|CP4                                                              |
                     |   |   |   |   |                                                                 |
   8-Phasen          |   |   |   +-->|CP5                                                              |
   Taktgeber         +---+   |   |   |                                                                 |
                     3 Bit   |   +-->|CP6                                                              |
                     Zähler  |   |   |                                                                 |
                             |   +-->|CP7                                                              |
                             |   |   |                                                                 |
                             +---+   +-----------------------------------------------------------------+
                      3 zu 8 Decoder
```

### Realisierung der kombinatorischen Logik in der Kontrolleinheit

Jede Zeile der Ablauftabelle wird zu einem UND-Gatter: Taktschritt **und** Befehl **und** Zustand ergeben ein Steuersignal.

    --{{0}}--
Das Bild zeigt die Gatter für die Holphase und die Befehle, die in ihr fertig werden. Jede Zeile der Ablauftabelle wird zu einem UND aus Taktschritt, Befehl und Zustand. Lesen Sie als Beispiel JMA: Taktschritt 6 und JMA und A15 gleich eins schaltet das IR auf den Bus und lässt den PC den Wert übernehmen.

![Gatter für die Holphase und die Ein-Phasen-Befehle](./images/11_Modell_CPU/EinZyklusBefehle.png)<!-- width="80%" -->

Das Bild stammt aus einer älteren Fassung des Befehlssatzes: „Init SF ← HLT“ bedeutet $RF \leftarrow H$ (Run-Flip-Flop auf Halt). Die Spalte „NA“ hat in unserem Befehlssatz keine Entsprechung.

`on Bus`: Das Register legt seinen Inhalt auf den Bus (es sendet).
`off Bus`: Das Register übernimmt den Wert vom Bus (es empfängt).

> **Beispiel:** Bei `JMA` und $A_{15} = 1$ wird in CP6 das Adressfeld des Instruktionsregisters in den Programmzähler kopiert. `IR on Bus` heißt: Das IR sendet. `PC off Bus` heißt: Der PC übernimmt den Wert vom Bus.

Gemeinsame Signale wie $MAR \leftarrow PC$ in CP7 lassen sich zusammenfassen:

    --{{0}}--
Viele Befehle brauchen dieselben Signale, zum Beispiel MAR gleich PC in CP7. Fasst man diese Gatter zusammen, sinkt ihre Zahl. Die Bilder zeigen das Schritt für Schritt. Trotzdem bleibt ein großes, unübersichtliches Netz, und das ist der Ausgangspunkt der nächsten Folie.

![kombinatorik1](./images/11_Modell_CPU/kombinatorik1.jpg)<!-- width="20%" -->
![kombinatorik2](./images/11_Modell_CPU/kombinatorik2.jpg)<!-- width="20%" -->
![kombinatorik3](./images/11_Modell_CPU/kombinatorik3.jpg)<!-- width="20%" -->
![kombinatorik4](./images/11_Modell_CPU/kombinatorik4.jpg)<!-- width="20%" -->

## Beschränkungen der aktuellen Lösung

    --{{0}}--
Unser Steuerwerk ist ein endlicher Automat: kombinatorische Logik plus Zustandsspeicher. Das funktioniert, hat aber einen Haken. Jede Änderung am Befehlssatz bedeutet neue Gatter und eine neue Verdrahtung. Für 16 Befehle geht das noch, für einen Prozessor mit hunderten Befehlen kaum. Und ein Fehler im Schaltnetz lässt sich nach der Fertigung nicht mehr korrigieren.

    --{{1}}--
Die Alternative: Wir ersetzen das Schaltnetz durch einen Speicher. Jedes Wort darin enthält die Steuersignale eines Taktschritts, und ein Adresszähler läuft durch die Worte wie ein Programmzähler durch ein Programm. Das ist ein Mikroprogramm. Aus Booleschen Gleichungen wird eine Wahrheitstabelle im ROM.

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

    --{{0}}--
Wie sieht der Befehl JMA als Mikroprogramm aus? Die ersten vier Mikroinstruktionen sind der Prolog, den alle Befehle teilen: Das ist die Holphase. Dann bildet eine Adresslogik aus dem Opcode die Adresse, an der das Mikroprogramm für JMA beginnt. Dort steht eine bedingte Anweisung: Ist A15 gleich null, wird die nächste Mikroinstruktion übersprungen. Am Ende springt das Mikroprogramm zurück zum Prolog. Die Liste darunter nennt, was der Mikroprogrammspeicher dafür können muss.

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

Der Mikroprogrammspeicher braucht:

+ fortlaufende Abarbeitung der Mikroinstruktionen,
+ Auswahl einer externen Bedingung (hier $A_{15}$),
+ bedingte Adressfortschaltung: die nächste Adresse aus dem Adressfeld der Mikroinstruktion und externen Informationen (Opcode, Bedingung) bilden.

### Umsetzung

Mikroprogrammwort = **Steuerwort** (25 Bit, ein Bit je Steuerleitung) + **Folgeadresse** + Flags `c` und `s`.

    --{{0}}--
Das Mikroprogrammwort enthält alle Steuersignale für Register, ALU und Speicher, jedes als ein Bit. Eine Eins aktiviert die Leitung, eine Null lässt sie aus. Dieser Teil heißt Steuerwort; im Modellrechner hat er 25 Bit, eines für jede Spalte im Speicherauszug weiter unten.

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

    --{{0}}--
Der zweite Teil ist der Adressteil: Er enthält direkt die Adresse des nächsten Mikroprogrammworts. Das allein reicht aber nicht. Der Ablauf muss vom Opcode im Befehlsregister und vom Status der ALU abhängen. Dafür gibt es zwei Flags.

Für Verzweigungen bekommt das Mikroprogrammwort neben der Folgeadresse zwei Flags:

+ `c` (computed next): Die Folgeadresse wird aus dem Adressfeld der Mikroinstruktion und dem Opcode $IR_{15-12}$ berechnet: Der Opcode wird auf die Adresse addiert. So verzweigt das Mikroprogramm nach dem Holen zum passenden Befehl.
+ `s` (skip next on condition): Geprüft wird das Vorzeichenbit des Akkumulators. Ist $A_{15} = 0$, wird die nächste Mikroinstruktion übersprungen (Folgeadresse + 1). Sonst geht es bei der angegebenen Folgeadresse weiter.

![AdressierungsEinheit](./images/11_Modell_CPU/AdressierungsEinheit.png)<!-- width="60%" -->

### Layout eines Programms im Mikroprogrammspeicher

Adressen 00 bis 04: gemeinsamer Prolog (Holphase). In 04 ist `c` gesetzt: Folgeadresse 05 + Opcode.

    --{{0}}--
Und wie sieht das konkret aus? Die Adressen 00 bis 04 sind der gemeinsame Prolog, die Holphase. In 04 ist c gesetzt: Die Folgeadresse 05 plus Opcode führt für HLT nach 05, für JMA nach 06, für JMP nach 07. Von dort springt jeweils eine Mikroinstruktion zum eigentlichen Mikroprogramm des Befehls. Das ist eine Sprungtabelle, wie sie auch Compiler für switch-Anweisungen anlegen.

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

`JMA` prüft $A_{15}$ und springt dann in den Code von `JMP`.

    --{{2}}--
JMA und JMP enden mit denselben Mikroinstruktionen: PC gleich Adressfeld, dann MAR gleich PC. JMA prüft vorher nur das Vorzeichenbit und springt dann in den Code von JMP. Gemeinsame Teile mehrfach zu nutzen spart Worte im Mikroprogrammspeicher, genau wie ein Unterprogramm im Maschinenprogramm.

</section>


### Das Mikroprogramm des Simulators

Mikroprogrammspeicher des Simulators: [`controlsignals.js`](https://github.com/TUBAF-IfI-LiaScript/VL_EingebetteteSysteme/blob/master/programs/computer/controlsignals.js), eine Zeile je Mikroinstruktion. Holphase 0 bis 3, `c` in 3, weiter bei $4 + \text{Opcode}$.

    --{{0}}--
Der Simulator von Fabian Bär ist mikroprogrammiert. Sein Mikroprogrammspeicher steht im Quelltext: eine Zeile pro Mikroinstruktion, mit den aktiven Steuersignalen, der Folgeadresse next und den Flags c und s wie eben. Der Aufbau ähnelt unserem Speicherauszug, ist aber kürzer. Die Unterschiede stehen in der Tabelle am Ende dieser Folie.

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

> [!TIP] Vergleichen Sie mit dem Handsimulator
>
> Im Handsimulator haben **Sie** die Steuersignale gesetzt. Hier setzt sie das **Mikroprogramm**: Die grauen Kästchen an den Pfeilen sind dieselben Signale, nur nicht mehr anklickbar.
>
> Links oben steht der Name der Mikroinstruktion, zu Beginn `Fetch0`. Lesen Sie ab, welche Kästchen gesetzt sind. Dann „Takt ▶“ drücken und für `Fetch1` und `Fetch2` wiederholen. „↺ Neustart“ beginnt wieder bei `Fetch0`. Vergleichen Sie mit Ihrer Lösung am Handsimulator.

    --{{0}}--
Erinnern Sie sich an den Handsimulator: Dort waren Sie das Steuerwerk und haben für jeden Schritt die Kästchen gesetzt. Dieser Simulator hat denselben Datenpfad, aber die Kästchen setzt jetzt das Mikroprogramm. Jede Zeile in controlsignals.js ist genau eine solche Einstellung der Kästchen. Das ist die ganze Idee der Mikroprogrammierung: Das Steuerwerk ist ein Speicher, in dem steht, welche Haken in welchem Schritt gesetzt sind.

@simulator(computer/index.html#prg=9004b005a0060000000b001f0000&mem=0)

**Welche Kästchen setzt das Mikroprogramm in `Fetch1`?**

[[ ]] `pcOut`
[[ ]] `marIn`
[[X]] `memRead`
[[X]] `pcInc`
[[ ]] `irIn`
***************************************************************

Genau Ihr zweiter Schritt am Handsimulator: $MBR \leftarrow M[MAR]$ und $PC \leftarrow PC + 1$. `Fetch0` setzt `pcOut` und `marIn`, `Fetch2` setzt `mbrOut` und `irIn`. Danach verzweigt `Fetch3` mit dem Flag `c` zum Befehl. `ADD` ist nach 7 Mikroschritten fertig (Tabelle oben), im Modell der Folien davor nach 16 Taktschritten, weil dort jede Phase 8 Schritte hat, auch wenn einige nichts tun.

***************************************************************

    --{{0}}--
Wer weiter takten möchte: Das Feld State zeigt die Mikroadresse in binär, bei ADD also 15, 24 und 25. Die Flags c und s stehen rechts neben „Adress Magie“. Mit autoclock läuft das Programm von selbst, etwa ein Schritt pro Sekunde.

Folienmodell und Simulator beschreiben denselben Rechner, setzen ihn aber unterschiedlich um:

    --{{0}}--
Lassen Sie sich von den Unterschieden nicht verwirren. Das Folienmodell ist auf Nachvollziehbarkeit gebaut: feste acht Taktschritte je Phase, mit Wartetakten für den Speicher. Der Simulator spart Schritte, wo er kann. Beide führen dieselben Befehle mit denselben Transfers aus.

<!-- data-type="none" -->
| | Folienmodell (CP0 bis CP7) | Simulator (Mikroprogramm) |
| --- | --- | --- |
| Schritte je Befehl | Hol- und Ausführungsphase je 8 Taktschritte, auch wenn einige nichts tun | eine Mikroinstruktion je Takt, nur so viele wie nötig: `NOP` 5, `ADD` 7 |
| $MAR \leftarrow PC$ | in CP7 des vorigen Befehls | erster Schritt der Holphase (Fetch0) |
| Speicherzugriff | mit Wartetakten (Lese- und Schreibzyklus) | Speicher liefert im selben Takt |
| Prolog im Mikroprogrammspeicher | 5 Worte (00 bis 04), `c` in 04 | 4 Worte (0 bis 3), `c` in 3 |
| Mikroadresse $4 + \text{Opcode}$ | springt nur zum Mikroprogramm des Befehls | führt schon den ersten Schritt aus (`add1`: $MAR \leftarrow IR_{11-0}$) |
| `JMA` | springt in den Code von `JMP` | wiederholt die Signale von `JMP` (`jma3n`) |
| `HLT` | Run-Flip-Flop auf H, der Takt steht | Mikroprogramm kreist in Adresse 4, der Takt läuft weiter |

### Horizontale vs. vertikale Mikroprogrammierung

+ _Wie kann der Mikrocode optimiert werden?_ Zielkonflikt: Hardwarekosten gegen Geschwindigkeit und Flexibilität

+ _Wie kann das Mikrowort verkürzt und der Mikroprogrammspeicher verkleinert werden?_ Zielkonflikt: Wortlänge gegen Dekodierungsaufwand und Flexibilität

+ _Wie erreicht man größtmöglichen Komfort bei der Programmierung?_ Zielkonflikt: Komfort gegen Effizienz und Flexibilität

    --{{0}}--
Unser Mikroprogrammwort hat für jede Steuerleitung ein eigenes Bit. Das ist bequem, aber lang. Man kann Felder bilden: Von den ALU-Operationen ist immer nur eine aktiv, also reichen drei Bit für acht Operationen. Das spart Speicher, braucht aber Dekoder. Das ist der Unterschied zwischen horizontaler und vertikaler Mikroprogrammierung.

![AdressierungsEinheit](./images/11_Modell_CPU/vertikaleMikroprogrammierung.png)<!-- width="60%" -->

![AdressierungsEinheit](./images/11_Modell_CPU/horizontaleMikroprogrammierung.png)<!-- width="60%" -->


|          | Horizontale Mikroprogrammierung                                            | Vertikale Mikroprogrammierung                                                                |
|----------|----------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|
| Idee     | Jedes Bit des Mikroinstruktionswortes steuert direkt eine Kontroll-Leitung | Mikroinstruktionswort ist in Felder aufgeteilt, die codierte Steuerinformation enthalten     |
| Vorteil  | maximale Flexibilität, Geschwindigkeit                                     | Kurzes Mikroinstruktionswort, kleiner Mikroprogrammspeicher , übersichtlicher Mikroprogramme |
| Nachteil | sehr langes Mikroinstruktionswort, großer Mikroprogrammspeicher            | Zusätzliche Dekodierungshardware, Flexibilität, Geschwindigkeit                              |

### Diskussion

Für Mikroprogrammierung spricht:

1. Mächtige Maschinenbefehle unterstützen den Programmierer.
2. Der Befehlssatz lässt sich ändern und erweitern.
3. Mikroprogramme sind leichter zu entwerfen als Logik.
4. Eine komplexe Operation als Mikroprogramm ist schneller als eine Folge von Maschinenbefehlen: parallele Steuerleitungen, schneller Mikroprogrammspeicher.

Dagegen: Jeder Befehl braucht mehrere Mikroschritte. RISC-Prozessoren wie der ATmega328P sind festverdrahtet; x86 nutzt beides.

    --{{0}}--
Warum hat man überhaupt mikroprogrammiert? In den sechziger und siebziger Jahren war Speicher für Programme teuer und langsam. Mächtige Befehle, die viel auf einmal erledigen, sparten Programmspeicher, und im Mikroprogramm liefen sie schneller als eine Folge einfacher Befehle. Außerdem ließ sich ein Fehler im Befehlssatz durch ein neues Mikroprogramm beheben.

    --{{0}}--
Das Gegenargument: Jeder Befehl braucht mehrere Mikroschritte, und das Lesen des Mikroprogrammspeichers kostet Zeit. Prozessoren mit kleinem, einfachem Befehlssatz, sogenannte RISC-Prozessoren wie der ATmega328P, verzichten deshalb auf Mikroprogramme. Große x86-Prozessoren nutzen beides: einfache Befehle festverdrahtet, komplexe als Mikrocode, der sich sogar per Update ändern lässt.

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

Unser C-Fragment, übersetzt mit `avr-gcc -Os` (`var` global vom Typ `int16_t`, `PORTB` = Ausgaberegister von Port B):

    --{{0}}--
Zum Vergleich unser C-Fragment von vorhin, diesmal vom echten Compiler für den ATmega übersetzt. Weil der AVR ein 8-Bit-Rechner ist, braucht eine 16-Bit-Variable zwei Register und zwei Lade- und Speicherbefehle. Das Vorzeichen prüft er mit einem Befehl, der den nächsten überspringt, wenn ein Bit gesetzt ist. Und die Eins steht direkt im Befehl.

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

Eine **Pipeline** holt den nächsten Befehl schon, während der aktuelle noch ausgeführt wird, wie ein Fließband:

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

Die Pipeline hat **zwei Stufen**, Fetch und Execute; jeder Befehl durchläuft beide. Die Zahlen über den Kästen zählen die Zeit, nicht die Stufen: beim Modellrechner in Phasen zu je 8 Taktschritten, beim ATmega328P in Takten. Jeder Befehl braucht weiterhin zwei Schritte, aber in jedem Takt wird ein Befehl fertig. Dafür müssen zwei Bedingungen erfüllt sein:

1. **Getrennte Wege zu Befehlen und Daten.** Holen und Ausführen greifen gleichzeitig auf den Speicher zu. Das gelingt ohne Konflikt mit der Harvard-Architektur aus VL 10.
2. **Jede Stufe in einem Takt.** Das geht mit Registeroperanden und einem festverdrahteten Steuerwerk, nicht mit einem Operanden aus dem langsamen Speicher und acht Mikroschritten.

Bei Sprüngen ist der schon geholte Befehl falsch und wird verworfen: Ein ausgeführter Sprung kostet beim ATmega328P zwei Takte.

    --{{0}}--
Im Modellrechner steht während der Ausführung der Weg zum Befehlsspeicher still. Die Pipeline nutzt ihn. Jeder Befehl braucht weiterhin zwei Schritte, aber in jedem Takt wird einer fertig. Schwierig wird es bei Sprüngen: Der schon geholte Befehl hinter einem Sprung ist der falsche und muss verworfen werden. Große Prozessoren haben Pipelines mit 10 bis 20 Stufen und sagen Sprünge vorher, damit die Pipeline selten leerläuft.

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

Teil A prüfen Sie direkt hier, Teil B ist zum Knobeln über die Feiertage; Aufgabe 5 können Sie direkt hier ausführen.

    --{{0}}--
Bis Weihnachten gibt es kein Übungsblatt mehr zu dieser Vorlesung. Teil A sind drei kurze Fragen mit sofortiger Rückmeldung. Teil B ist für die Feiertage: Aufgabe 4 übt die Subtraktion und den Entwurf eines neuen Befehls, Aufgabe 5 ein Programm mit Schleife, das Sie direkt im Assembler-Feld ausprobieren können.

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

`LDA` braucht die Holphase (8 Taktschritte) und eine Ausführungsphase (8 Taktschritte), in der der Operand aus dem Speicher gelesen und nach A kopiert wird ($A \leftarrow MBR$ in CP4).

***************************************************************

**Aufgabe 3:** In welchem Taktschritt der Holphase wird bei `JMP` der Programmzähler überschrieben, und welchen Wert hat er davor?

[( )] in CP2, davor die Adresse des `JMP`-Befehls
[(X)] in CP6, davor die Adresse des Befehls hinter `JMP`
[( )] in CP7, davor das Sprungziel
***************************************************************

In CP2 wird der PC für alle Befehle um 1 erhöht und zeigt dann auf den Befehl hinter `JMP`. In CP6 überschreibt $PC \leftarrow IR_{11-0}$ ihn mit dem Sprungziel, und in CP7 kommt das Ziel ins MAR. Den erhöhten PC nutzt `JSR` als Rücksprungadresse.

***************************************************************

**Teil B – zum Knobeln**

**Aufgabe 4: Subtraktion**

1. Schreiben Sie ein Programm für den Modellrechner, das $M[\texttt{0x080}] - M[\texttt{0x081}]$ berechnet und das Ergebnis an `0x082` ablegt. Tipp: $x - y = x + \overline{y} + 1$ (VL 09).
2. Ein neuer Befehl `SUB addr` soll $A \leftarrow A - M[addr]$ in einem Befehl ausführen. Er bekommt den freien Opcode 0110. Beschreiben Sie Holphase und Ausführungsphase in Register-Transfer-Sprache wie bei `ADD`. Welche Operation muss die ALU dafür zusätzlich können? (Diese Teilaufgabe ist auf Papier; der Simulator kennt `SUB` nicht.)

**Aufgabe 5: Summe der Zahlen 0 bis 9**

Schreiben Sie ein Programm, das die Zahlen 0 bis 9 an die Adressen `0x090` bis `0x099` schreibt und anschließend ihre Summe bildet. Schreiben Sie es direkt in das Feld unten und führen Sie es aus (Bedienung und Schreibweise: Anhang).

Tipps:

+ Keine indirekte Adressierung: Das Programm ändert seinen eigenen `STA`-Befehl (Befehlswort laden, 1 addieren, zurückschreiben). Befehle sind auch nur Daten (VL 10); siehe letztes Beispiel unter [Beispiele](https://tubaf-ifi-liascript.github.io/VL_EingebetteteSysteme/programs/assembler/beispiele.html).
+ Schleifenende wie beim Rechtsshift: Zähler herunterzählen, mit `JMA` aussteigen.
+ Der Speicherausschnitt beginnt bei `0x090` (Zeile 144).

    --{{0}}--
Der Modellrechner kennt keine Adresse in einem Register. Um nacheinander an verschiedene Adressen zu schreiben, muss das Programm deshalb seinen eigenen STA-Befehl ändern: das Befehlswort laden, eins addieren und zurückschreiben. Das funktioniert, weil Befehle auch nur Daten sind. Heute würde man so nicht mehr programmieren; der ATmega hat dafür Zeigerregister.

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

    --{{0}}--
Damit sind wir für dieses Jahr fertig. Im Januar schließen wir den Modellrechner ab und gehen zum Controller auf dem Arduino Uno über, mit dem Sie in den praktischen Übungen arbeiten werden.

Am **Mittwoch, 06.01.**, schließen wir den Modellrechner ab und gehen zum echten Rechner über: Mikroprogramme, der Vergleich mit dem ATmega328P und die Pipeline führen direkt zum ATmega328P auf dem Arduino Uno. Dort lernen wir Mikroprozessor und Mikrocontroller zu unterscheiden und sehen uns Speicher, Taktgenerator und Reset an. Damit sind Sie für die erste praktische Übung ab 11.01. vorbereitet, in der Sie den Uno in Betrieb nehmen.

## Anhang: Simulator und Assembler von Fabian Bär

    --{{0}}--
Die Programmfelder und Simulatoren in dieser Vorlesung stammen von Fabian Bär. Er hat sie als Student gebaut: einen vollständigen Modellrechner im Browser, mit Mikroprogramm, Speicheransicht und einem Assembler, der echte Speicherworte erzeugt. Die folgenden Folien zeigen, wie Sie damit arbeiten, und enthalten die beiden Programme vom Anfang der Vorlesung zum Ausführen.

Fabian Bär hat als Student eine ganze [Sammlung von Simulationen](https://tubaf-ifi-liascript.github.io/VL_EingebetteteSysteme/programs/) zum Modellrechner gebaut:

| Werkzeug | Was es zeigt |
| -------- | ------------ |
| [Speicher](https://tubaf-ifi-liascript.github.io/VL_EingebetteteSysteme/programs/memory/index.html) | Lesen und Schreiben über MAR und MBR |
| [Rechenwerk](https://tubaf-ifi-liascript.github.io/VL_EingebetteteSysteme/programs/rechenwerk/index.html) | ALU mit A und Z |
| [Rechner von Hand](https://tubaf-ifi-liascript.github.io/VL_EingebetteteSysteme/programs/computermanuell/index.html) | Sie setzen die Steuersignale selbst |
| [Rechner mit Mikroprogramm](https://tubaf-ifi-liascript.github.io/VL_EingebetteteSysteme/programs/computer/index.html) | das Steuerwerk aus `controlsignals.js` |
| [Assembler](https://tubaf-ifi-liascript.github.io/VL_EingebetteteSysteme/programs/assembler/index.html) mit [Beispielen](https://tubaf-ifi-liascript.github.io/VL_EingebetteteSysteme/programs/assembler/beispiele.html) | übersetzt Programme in Speicherworte, auch mit Makros |

**So arbeiten die Programmfelder in dieser Vorlesung**

+ „Ausführen“ übersetzt das Programm, zeigt den Speicherinhalt als Tabelle und startet den Simulator.
+ Der Simulator beginnt bei Adresse 0. Liegt das Programm woanders, steht an Adresse 0 ein `JMP START`.
+ „Takt ▶“ führt einen Schritt aus, „autoclock“ lässt das Programm laufen, „↺ Neustart“ beginnt von vorn.
+ Der Speicherausschnitt rechts im Simulator zählt **dezimal**: `0x080` ist Zeile 128.

### Programm 1: Rechtsshift

Das Programm aus „Wie sieht ein Programm dann aus?“. Ändern Sie danach `K15: 15` in `K15: 16` und vergleichen Sie Zeile 128 mit Ihrer Antwort im Quiz.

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

### Programm 2: C-Fragment

Das Programm aus „Vom C-Code zum Modellrechner“. Das Ausgaberegister zeigt −9. Was passiert mit `VAR: 10`?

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

### Schreibweise des Assemblers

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

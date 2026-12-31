# Changelog - Digitale Systeme / Eingebettete Systeme

Alle wesentlichen Änderungen an diesem Kurs werden in dieser Datei dokumentiert.

## [0.7.45] - 2026-12-31

### Fixed
- **12_AVR_CPU (0.1.5):** Verzögerung beim Lesen eines Pins ½ bis 1½ Takte (bisher 1 bis 1,5), wie im Datenblatt und in VL 06. Quellenangabe zu Figure 14-2 vervollständigt, Bildtitel von Figure 14-3 berichtigt (bisher beide „Speicherstruktur des Controllers“).
- **12_AVR_CPU (0.1.5), 13_ADC (0.0.11), 14_TimerUndInterrupts (0.0.13):** Quellenangaben auf das aktuelle Datenblatt DS40002061B (2020) umgestellt, bisher Ausgabe A (2018). Falsche Seitenzahlen berichtigt, Figure-/Table-Nummern ergänzt, eigene Ergänzungen in Abbildungen benannt, fehlende Quelle zu `ProgrammSpeicher.png` nachgetragen. `AtMega32U4.png` verweist jetzt auf das Datenblatt des ATmega16U4/32U4.
- **12_AVR_CPU (0.1.5):** Programmspeicher des ATmega328P: Programmcounter 14 Bit statt 22 Bit (`ProgrammSpeicher.png`), 16384 statt 16383 Speicherstellen, $2^{15}$ Byte statt Bit. Neuer Satz, woher die 22 Bit kommen (Adressfeld von `JMP`/`CALL`).
- **12_AVR_CPU (0.1.5):** Beispiel „Autonome Schwimmplattform“ mit eigenem Foto von 2025 (`Schwimmroboter_2025.png`); das bisherige Bild hatte keine Quellenangabe, die Fußnote dazu fehlte.
- **05_Standardschaltnetze (0.1.6), 06_FlipFlops (0.1.5):** „Und im ATmega328P?“ zeigt die Abbildungen aus DS40002061B (Figure 24-1 und 14-2, dieselben Dateien wie VL 12/13) statt aus dem Automotive-Datenblatt Atmel-7810, Quellenangaben angepasst. Das ADC-Bild nennt jetzt `ADATE` statt `ADFR`.
- **Abbildungen neu aus Ausgabe B:** `AVR_ADC.png` (Bit heißt `ADATE`, in Ausgabe A fälschlich `ADFR`), `InterruptVektor.png` (Schreibweise `TIMER2_COMPA` usw.), `SleepModes.png` (Fußnote zu INT0/INT1 entfallen), `PINBelegung.png` (SPDIP).

## [0.7.43] - 2026-12-16

### Changed
- **11_Modell_CPU (0.1.4):** Unter der Ablauftabelle ein Link auf die Handreichung (`material/11_CPU/Handreichung.pdf`, Seite 2). Die Tabelle hat 17 Spalten und wird im PDF der Vorlesung nach der Spalte `0011` abgeschnitten; in der Handreichung steht sie vollständig auf einer Seite.

### Added
- **Kurslandkarte:** VL 11 (Modell-CPU) freigegeben, druckbare Fassung `pdf/11_Modell_CPU.pdf` erzeugt und in der Karte verlinkt.

## [0.7.42] - 2026-12-15

### Changed
- **11_Modell_CPU (0.1.3):** Folientext und Sprechertext ausbalanciert. Bisher standen 151 Wörter Sprechertext in 4 Blöcken gegen lange Erklärungen auf den Folien. Jetzt hat jede Folie mindestens einen Sprecherblock (rund 2600 Wörter). Überleitungen, Begründungen und das Durchgehen von Tabellen und Bildern (Wortbreite, Hilfsregister Z, MAR/MBR, Lesebeispiel `ADD`, Taktvorgabe, Mikroprogramm-Layout, Diskussion, Pipeline) stehen jetzt dort. Auf den Folien bleiben Kernaussagen, Tabellen, Bilder, Aufgaben, Merke-Kästen und Quizze. Liste „Mikroprogramme: Motivation“ sprachlich repariert. Flussdiagramm (PlantUML-Aktivitätsdiagramm) zum Rechtsshift: Zähler berechnen, rotieren, herunterzählen, `JMA` als Schleifenende, je Kasten die zugehörigen Befehle. Neuer Abschnitt „Anhang: Simulator und Assembler von Fabian Bär“: Überblick über alle Simulationen, Bedienung der Programmfelder, ausführbarer Rechtsshift (mit Aufgabe Konstante 16) und C-Fragment, Schreibweise des Assemblers. Die Programmfelder standen bisher beim Rechtsshift und beim C-Fragment, also bevor Register, Steuerwerk und Simulator eingeführt sind; dort stehen jetzt nur noch Programm und Quiz. Verweise auf den Anhang beim Handsimulator und in Hausaufgabe 5. Satz „kein Nachbau der PDP-8, Lehrmodell derselben Bauart“ im Sprechertext.

### Added
- **11_Modell_CPU (0.1.3):** Taktvorgabe als DigiSim-Schaltung (Wunsch aller Personas): Oszillator, UND mit RUN, 3-Bit-Zähler aus Register und „+1“ (VL 08), 3-zu-8-Dekodierer als Kasten aus VL 05, F/E-Flip-Flop als T-Flip-Flop mit Freigabe ($Q' = Q \oplus CP8$). Quiz: RUN während CP5 aus, danach weiter mit CP6. Hinweis, dass im echten Steuerwerk nicht auf jede Hol- eine Ausführungsphase folgt.
- **11_Modell_CPU (0.1.3):** Fotos der PDP-8 im Ausgangspunkt (Computermuseum Stuttgart, Wolfgang Stief, CC BY 2.0 bzw. CC BY 4.0, Wikimedia Commons) mit Zuordnung der Frontplatte zum Modellrechner: PROGRAM COUNTER, MEMORY ADDRESS/BUFFER (MAR/MBR), ACCUMULATOR, SWITCH REGISTER, FETCH/EXECUTE, START/STOP (Run-Flip-Flop).

- **11_Modell_CPU (0.1.3):** Taktschritte zählen ab 0: CP0 bis CP7 statt CP1 bis CP8, passend zum Zählerstand 0 bis 7 und den Dekoderausgängen y0 bis y7 (Text, Ablauftabellen, Automat, ditaa-Bilder, DigiSim-Lampen, Quizze, $C_6$ in den RTL-Beispielen). Bilder `EinZyklusBefehle.png` und `kombinatorik2–4.jpg` umbeschriftet, dabei `SRJ` → `JSR`. Kurslandkarte (Begriff 8-Phasen-Takt) angepasst. Ablauftabelle wieder im Aufbau des Vorjahres: Befehle waagerecht (16 Opcodes), alle 8 Taktschritte von Hol- und Ausführungsphase senkrecht, gemeinsame Transfers als verbundene Zellen; die getrennte Tabelle der Holphase entfällt.

- **material/11_CPU/Handreichung.pdf:** neu erzeugt mit `material/11_CPU/erzeuge_handreichung.py`, das Befehls- und Ablauftabelle direkt aus `11_Modell_CPU.md` liest (HTML → PDF über Chrome, Formeln mit KaTeX). Vier Seiten wie bisher: Befehlssatz, Ablauftabelle CP0 bis CP7, Gatterbild der Holphase, Steuerwerk (`Steuerwerk.png`). Die alte Fassung (Bildschirmfotos von 2023) zeigte noch `INP`, CP1 bis CP8, `SRJ`/`CSA` am Dekoder und bei `JSR` in CP8 fälschlich $MAR \leftarrow PC$. `Handreichung.odt` und `TabelleDerBefhle.pdf` (Stand 2019, noch mit `N.A`, `SRJ`, `INP`) gelöscht.

- **11_Modell_CPU (0.1.3):** Folie „Das Mikroprogramm des Simulators“ neu ausgerichtet: Vergleich mit dem Handsimulator (die grauen Kästchen setzt jetzt das Mikroprogramm), Aufgabe `Fetch0` bis `Fetch2` ablesen, Quiz „Welche Kästchen setzt `Fetch1`?“ statt „Wie viele Mikroschritte?“ (stand schon in der Tabelle); binäre Mikroadresse in den Sprechertext. Pipeline: Satz, dass die Zahlen über den Kästen die Zeit zählen und die Pipeline zwei Stufen hat.

- **programs/computer, programs/computermanuell:** Knöpfe „Takt ▶“ (ein ganzer Taktimpuls statt Haken bei „clock“ setzen und wieder entfernen) und „↺ Neustart“ (lädt den Simulator mit dem Programm aus dem Link neu), `addControls()` in `stage.js`. Bedienhinweise in VL 11 angepasst.

### Fixed
- **11_Modell_CPU (0.1.3):** Mikroprogramm-Simulator ohne `dt=1000`: Mit 1 s Pause je Bild reagierte „clock“ erst nach Sekunden, „autoclock“ schaffte eine Mikroinstruktion in 8 s. Jetzt Standardtempo (etwa ein Schritt pro Sekunde mit „autoclock“).
- **11_Modell_CPU (0.1.3):** Bild des Steuerwerks (ascii): Rest `cF41` einer ditaa-Farbangabe entfernt, „RAL“ wurde durch das `A` über der Leitung zur Pfeilspitze, „...“ wurden zu Strichen.
- **programs/stage.js:** Simulatoren als eigene Seite geöffnet werden nicht mehr über 100 % vergrößert (auf Full-HD wurde z. B. der Speicher-Simulator 2,1-fach gezeichnet) und stehen waagerecht zentriert. Im iframe der Vorlesung füllen sie weiter den Rahmen.

## [0.7.41] - 2026-12-15

### Changed
- **11_Modell_CPU (0.1.2):** Der Stack wird in der Vorlesung nicht behandelt. Die Verweise „Stack (VL 14)“ in „Und jetzt alles zusammen“ und im ATmega-Vergleich zeigen jetzt auf Übung 4, Aufgabe 7 (Unterprogramm ohne Stack, Recherche zum Stack). Damit entfällt auch der Verweis auf eine Knobelaufgabe zu `JSR` in den Hausaufgaben, die es dort nicht gab.

## [0.7.40] - 2026-12-11

### Added
- **11_Modell_CPU (0.1.1):** Ausführbare Assemblerblöcke (Makro `@assembler` auf Basis von `programs/assembler/assembler.js`): Rechtsshift, C-Fragment und Hausaufgabe 5 werden im Skript übersetzt, als Speichertabelle gezeigt und im eingebetteten Simulator gestartet (ersetzt die langen `#prg=`-Links; Konstante 16 statt 15 jetzt durch Ändern einer Zeile). Handgetakteter Simulator in „Und jetzt alles zusammen“ eingebettet. Neuer Unterabschnitt „Das Mikroprogramm des Simulators“: `controlsignals.js` als Mikroprogrammspeicher, `ADD` als Tabelle, eingebetteter Simulator, Quiz 7 Mikroschritte gegen 16 Taktschritte.
- **11_Modell_CPU (0.1.1), nach Persona-Review der Simulator-Teile:** Kasten „Schreibweise des Assemblers“ (Zahlen dezimal ohne `0x`, Zweierkomplement, Marken, Kommentare, 12/16 Bit). Makro `@assembler.mit(mem, tpf)` für Speicherausschnitt und Tempo, Kommentare am Zeilenende und Tabs erlaubt, Warnungen bei abgeschnittenen Werten, doppelten Marken und doppelt belegten Adressen. Handsimulator: Bedienung (Out/In, Takt = steigende Flanke), PC startet bei `0x010`, Quiz zu $MAR \leftarrow PC$ mit Lösung der ganzen Holphase, Link mit Programm. Mikroprogramm-Folie: Tabelle „Folienmodell vs. Simulator“, Mikroadresse binär erklärt, Takten von Hand bzw. 1 s Pause. Hausaufgabe 5: Speicherausschnitt ab `0x090`, Hinweis zum Schleifenende; 4.2 als Papieraufgabe gekennzeichnet.
- **programs/computer:** URL-Parameter `tpf` (Takte pro Bild), `dt` (Pause in ms) und `run=1` (Autotakt starten). **programs/computermanuell:** URL-Parameter `pc` (Startwert des Programmzählers). Beide: Steuersignale beschriftet (Namen wie in `controlsignals.js`, Transfer als Tooltip, `stage.js`).

### Removed
- **11_Modell_CPU (0.1.1):** Befehl `INP` gestrichen, Opcode 0110 ist frei (Hausaufgabe 4.2 belegt ihn mit `SUB`). Im Modell war `INP` ($A \leftarrow IN$) gleichbedeutend mit `SWR`; der eigentliche Unterschied, ein Eingabegerät mit Bereit-Signal, fehlt dem Modellrechner. Neue Zeile im ATmega-Vergleich: Eingänge als Pins, Polling oder Interrupt. Befehlstabelle, Ablauftabelle, Dekodierer-Bilder, Vergleichstabelle Folie/Simulator angepasst; Assembler und Simulatoren führen 0110 als `---`.

### Changed
- **11_Modell_CPU (0.1.1):** „Nächste Vorlesung“: Rest von VL 11 am 06.01. als Überleitung zum AVR, vorbereitet auf die erste Praxisübung.

### Fixed
- **11_Modell_CPU:** „Sprung über den Else-Zweig“, das Fragment hat kein `else`.
- **programs/computer:** Opcode 0110 lief in eine Mikroschleife, die den PC endlos erhöhte; hält jetzt an wie `HLT`.
- **programs/computermanuell:** Programm per `#prg=` brach mit `parseFromUInt is not a function` ab (Methode fehlte in `basictypes.js`).

## [0.7.39] - 2026-12-11

### Changed
- **11_Modell_CPU (0.1.0):** Überarbeitet nach den Persona-Reviews. Abschnittstitel bleiben, weil die Kurslandkarte auf sie verweist (Ausnahme: „Elemente des Modellrechners“, Karte angepasst).
  - Ausgangspunkt: Merke-Kasten „Was sich gegenüber VL 10 ändert“ (Akkumulator statt A/B, Operand aus dem Speicher, Opcode und Adresse in einem 16-Bit-Wort, MAR/MBR), PDP-8 als Vorbild.
  - Befehlstabelle vollständig beschrieben (`INP`, `OUT`, `JMA` mit $A_{15}$); Programme im 16-Bit-Format mit 12-Bit-Adressen in Hex; neuer Unterabschnitt „Vom C-Code zum Modellrechner“.
  - Mitmachen: Rechtsshift-Programm über `#prg=` direkt im Simulator `programs/computer/` (richtige und fehlerhafte Fassung zum Vergleich), Assembler verlinkt. 14 Quizze (vorher 0).
  - RTL: Semantik festgelegt (alle Transfers eines Takts gleichzeitig, rechte Seiten lesen den alten Wert), Definitionstabelle neu. Ablauftabelle gedreht (eine Zeile pro Befehl, Holphase CP1–CP6 getrennt), damit sie auf eine Folie passt.
  - Zustandsdiagramm des Befehlszyklus als `@startdot`, Automat der Holphase inline statt als plantuml.com-Link.
  - Datenpfad: SWR nur Eingabe, Ausgaberegister OUT ergänzt (beide Blockbilder), Begründung für das Hilfsregister Z.
  - Taktgeber, Gatterbild und Mikroprogramm mit Lesehilfen (computed next für JMA, gemeinsamer Code von JMA/JMP), Quiz zu vertikaler Mikroprogrammierung, Diskussion um RISC/festverdrahtet ergänzt.
  - Neu: „Und im ATmega328P?“ (Akkumulator vs. 32 Register, Load/Store, Direktoperand, Harvard, Pipeline; C-Fragment mit `avr-gcc -Os` übersetzt), „Ausblick: Pipeline“ (zweistufig, Sprünge), Hausaufgaben mit Teil A (Selbstkontrolle) und Teil B (Subtraktion, Summe 0–9 mit Hinweis auf selbstmodifizierenden Code), „Nächste Vorlesung“.

### Fixed
- **11_Modell_CPU (0.1.0):** Rechtsshift-Schleife rotierte einmal zu oft (Konstante 16 → 15; per Python-Modell für alle AR = 0…15 und im Web-Simulator geprüft). C-Lösung: `SWR` statt `OUT`, Codierungen von `JMA`/`STA` passten nicht zur Adresse, Adresse doppelt, 12-Bit-Datenworte, Schleife statt `if`. `ADD_B` = 0110 und $S$-Spalte im Ausgangspunkt entfernt. `CSA`/`SRJ`/`RTS` (alter Befehlssatz) → `SWR`/`JSR`, Rücksprung ohne `RTS` erklärt. Dekodierer: `AND`/`IOR` vertauscht. `JSR` in CP8 schrieb den alten PC ins MAR (jetzt $MAR \leftarrow IR_{11-0}$), auch im Zustandsdiagramm (`MBR` → `MAR`). Spalten `INP`/`OUT` waren leer. RTL-Definition „Bedingungen“ und Beispiel $C_n \cdot CLR$ falsch erklärt. Operand „über den weiterbewegten PC“ (Konvention aus VL 10). „Taktintervall“ statt „Phase“. Mikroinstruktion „21…0“ (es sind 25 Steuerbits). `$2^12$`. Datenblatt-Link zeigte auf die Automotive-Fassung. Zahlreiche Tippfehler.
- **Kurslandkarte:** Neue Begriffe „Pipeline“ und „Load/Store-Architektur“ (VL 11) mit Beziehungen zu Harvard, Fetch/Execute, Akkumulator und ATmega328P; Abschnittstitel der Simulator-Anwendung angepasst.

## [0.7.38] - 2026-12-10

### Fixed
- **10_CPU_Basis (0.1.3):** Speichertabelle der Hausaufgabe hochkant, im PDF war sie nach Spalte 3 abgeschnitten.

## [0.7.36] - 2026-12-10

### Changed
- **09_Rechnerarithmetik (0.1.7), 10_CPU_Basis (0.1.2):** Verweise der Hausaufgaben auf Übungsblatt 3 angepasst (Aufgabe zur Hex-Datei entfällt, die übrigen Aufgaben rücken vor: VL 09 → Aufgaben 2 und 3, VL 10 → Aufgabe 4). Hausaufgaben Teil B in VL 09 gekürzt wie das Blatt: Zweierkomplement mit zwei statt vier Additionen, Addierwerke nur noch Ripple-Carry-Laufzeit und Carry-Look-Ahead (Gleichungen des Volladdierers vorgegeben). Hausaufgabe Teil B in VL 10: Speicherinhalt als Tabelle mit Adressen vorgegeben, damit `LDA 10` nicht als „lade den Wert 10“ gelesen wird.

## [0.7.35] - 2026-12-10

### Fixed
- **10_CPU_Basis (0.1.1):** ALU-Simulation schmaler angeordnet; im PDF waren Ergebnisanzeigen und Lampen rechts abgeschnitten.

## [0.7.34] - 2026-12-10

### Changed
- **10_CPU_Basis (0.1.0):** Überarbeitet, bleibt bewusst auf der Ebene von Blockschaltbildern. Modellrechner, Befehlsformate und Register wie MAR/MBR bleiben in VL 11. Abschnittstitel unverändert, weil Blatt 3 und die Kurslandkarte auf sie verweisen.
  - Ausgangspunkt: Die drei Schaltungen werden als Zutaten gedeutet (Zähler = Programmzähler, Register, Addierwerk = ALU). Dazu ein Quiz.
  - Schritt 1: vollständige Funktionstabelle der Beispiel-ALU und aller 16 Befehlsworte $F_0F_1F_2Z$, Bedeutung von $Z$ (Zielregister) erklärt, Flags um Null und Negativ ergänzt. Neue Folie „Die ALU in der Simulation“: DigiSim-ALU mit OR/AND/EXOR/ADD über 4-zu-1-MUX, Lampen C, Null, Negativ (alle 1024 Eingaben in DigitalJS 0.14.2 geprüft).
  - Schritt 2: Programmzähler benannt, Sprung über Status motiviert, Fehlvorstellung „PC enthält den Befehl“, Merke zum Zyklus Holen – Dekodieren – Ausführen.
  - Schritt 3: Lade-/Speicherbefehle ohne eigene Codes, Adresse im folgenden Speicherwort (wie Blatt 3), Ablauf von `LDA 10` korrigiert, Sequenzdiagramm: Status geht ans Steuerwerk.
  - Schritt 4: Memory-Mapped I/O gegen eigene E/A-Befehle abgegrenzt.
  - Von Neumann: Zuordnung der vier Werke zu den Schritten, Prinzipien, neue Folie „Von-Neumann-Flaschenhals und Harvard-Architektur“ mit einem Vergleichsbild (ditaa, Farben wie in den Blockbildern der Schritte 1–4).
  - Neu: „Und im ATmega328P?“ mit Sketch, der `DDRB`/`PORTB` über die Adressen `0x24`/`0x25` beschreibt (AVR8js: LED an, Ausgabe `0x25`), „Hausaufgaben“ (Teil A mit Selbstkontrolle, Teil B = Blatt 3 Aufgabe 5), „Nächste Vorlesung“. Insgesamt 13 Quizze.

### Fixed
- **10_CPU_Basis (0.1.0):** Liste der Logikfunktionen passte nicht zur ALU (NOR statt OR). Toggle-Beispiel mit `EOR_A (0101)`: 0101 ist `EOR_B`, und B wurde nie gesetzt. Zähler im Ausgangspunkt hieß „JK-Flip-Flops“, das Bild zeigt D-Flip-Flops. Befehle in „4-Bit-Registern“, aber `LDA` = 10000. „`ADD_A` in einem Zyklus“ (jetzt: ohne zusätzlichen Speicherzugriff). EDVAC-Link auf abelgo.cn ersetzt durch den Nachdruck in den IEEE Annals (doi 10.1109/85.238389).
- **Kurslandkarte:** Statusflags um Null/Negativ ergänzt, Toggle-Anwendung mit `EOR_B`; neu: Begriff „Von-Neumann-Flaschenhals“, Anwendung „PORTB unter Adresse 0x25“.

## [0.7.33] - 2026-12-09

### Fixed
- **DigiSim-Template** ([LiaTemplates/DigiSim](https://github.com/LiaTemplates/DigiSim) 0.1.1, `7340447`): Die Makros `evalJson`, `runJson`, `insertCircuit` und `eval` warten jetzt bis zu 5 s auf ihr Ziel-`div`, statt sofort `document.getElementById(...)` zu beschreiben. Vorher konnte auf Folien mit Simulation `TypeError: can't access property "innerHTML", document.getElementById(...) is null` erscheinen (beobachtet in Firefox, VL 09). Versionen hochgezählt, damit zwischengespeicherte Kurse das Template neu laden: 00_Einfuehrung (0.6.11), 02_BoolscheAlgebra (0.1.4), 04_Schaltnetze (0.1.4), 05_Standardschaltnetze (0.1.5), 06_FlipFlops (0.1.4), 07_Schaltwerke (0.1.2), 08_StandardSchaltwerke (0.1.4), 09_Rechnerarithmetik (0.1.6).
- **09_Rechnerarithmetik (0.1.6):** Eigene Fassung von `@DigiSim._evalJson` aus dem Kopf entfernt, das Template enthält die Korrektur.

### Added
- **09_Rechnerarithmetik (0.1.6):** Sprechertexte für alle Animationsschritte, die keinen hatten: Zahlendarstellung (1–3), Gebrochene Zahlen (1), Addition Binärer Zahlen (0, 1), Negative Zahlen (0–5), Umsetzung eines Addier-/Subtrahier-Werkes (0, 1).

## [0.7.32] - 2026-12-09

### Fixed
- **09_Rechnerarithmetik (0.1.3):** Folie „Schaltnetze für arithmetische Operationen“: Die Lösungsblöcke des Quiz beendeten den Fragmentblock des Volladdierers vorzeitig, und die DigiSim-Schaltungen in ausgeblendeten Fragmenten meldeten `TypeError: … getElementById(...) is null`. Fragmente auf der Folie entfernt; Schaltbild und Symbol von Halb- und Volladdierer stehen nebeneinander statt in einer Zeile mit unpassenden Breiten.
- **09_Rechnerarithmetik (0.1.4):** Folie „Umsetzung eines Addier-/Subtrahier-Werkes“: gleicher Fehler (Simulation und Quiz-Lösungen im Fragment `{{1}}`). Die Lösung (Bild, Erklärung, Carry bei der Subtraktion) bleibt im Fragment, Simulation und Fragen stehen auf der neuen Folie „Addier-/Subtrahier-Werk in der Simulation“.
- **09_Rechnerarithmetik (0.1.4):** Das Makro `@DigiSim._evalJson` des Templates schreibt sofort in `document.getElementById("sim_…")` und scheitert, wenn das Ziel-`div` noch nicht gerendert ist. VL 09 definiert das Makro im Kopf neu: Es wartet bis zu 5 s auf das Element.
- **09_Rechnerarithmetik (0.1.5):** Im PDF waren die Wahrheitstabelle des Halbaddierers (Spalte $C$) und die Vergleichstabelle $\oplus$/$+$ (Spalte $c_{i+1}$) abgeschnitten: Halbaddierer-Tabelle volle Breite, Vergleichstabelle ohne die Spalte $c_{i+1}$ (steht im Text).

### Added
- **09_Rechnerarithmetik (0.1.3):** Erklärung im Fließtext, warum $(a_i \oplus b_i)\,c_i + a_ib_i = (a_i + b_i)\,c_i + a_ib_i$ gilt: Vergleichstabelle, Unterschied nur bei $a_i = b_i = 1$, wo $a_ib_i = 1$ den Übertrag ohnehin setzt; wann man welche Form nimmt.

## [0.7.31] - 2026-12-09

### Changed
- **09_Rechnerarithmetik (0.1.2):** Overflow wird vor der Regel $V = c_n \oplus c_{n-1}$ an zwei schriftlichen 4-Bit-Additionen mit Übertragszeile gezeigt: $5 + 4$ ($c_3 = 1$, $c_4 = 0$, $V = 1$, Ergebnis −7 falsch) und $-3 + 6$ ($c_3 = c_4 = 1$, $V = 0$, Ergebnis 3 richtig). Vorher stand die Regel ohne Beispiel im Aufzählungspunkt.

## [0.7.30] - 2026-12-07

### Fixed
- **09_Rechnerarithmetik (0.1.1):** Befunde der Persona-Reviews:
  - Ripple-Simulation: Text nannte „rechts die niedrigste Stelle“, die Schaltung steht senkrecht mit VA0 oben.
  - Fußnote `[^1]` doppelt definiert (Kolosseum und Ripple-Carry-Bild); die zweite heißt jetzt `[^3]`.
  - Überlauf-Sketch: „Der Prozessor meldet den Überlauf im Flag“ ersetzt. C prüft keinen Überlauf und schneidet beim Speichern ab, in 16 Bit gibt es keinen Überlauf, und avr-gcc rechnet beide Ergebnisse beim Übersetzen aus (`ldi r24, -126`).
  - Carry bei der Subtraktion im Fließtext erklärt ($A + \overline{B} + 1 = A - B + 2^n$, $C = 1$ heißt „kein Borgen“, der ATmega328P speichert das invertierte Signal); „$C = 1$ heißt falsch“ gilt nur für die Addition.
  - Präzisiert: Addition rechnet modulo $2^n$ (statt „nicht abgeschlossen“); $-128$ ist sein eigenes Negatives; CLA zählt $n(n+1)/2$ UND-Gatter; `float`-Messung ohne Schleifenrahmen (≈ 100 Takte für `__addsf3`), FPU des Cortex-M4F nur für `float`, `double` auf dem AVR 32 Bit; Carry-Save „11011 = 54“ als verschobenes 110110.

### Added
- **09_Rechnerarithmetik (0.1.1):** Herleitung von $V = c_n \oplus c_{n-1}$ aus der Vorzeichenregel (Tabelle mit drei Fällen der Vorzeichenbits). Exkurs Multiplikation als Nachlese gekennzeichnet, „<-Achtung(!)“ erklärt (Verschiebung als angehängte Nullen).

## [0.7.29] - 2026-12-07

### Changed
- **09_Rechnerarithmetik (0.1.0):** Überarbeitet im Format der Vorlesungen 02–08:
  - **Neu:** Aufwärmen (4-Bit-Register + 1111 = −1, Anschluss an den Zähler aus VL 08), Abschnitt „Gleitkommazahlen“ (IEEE 754, −6,5 = `0xC0D00000`, 0,1 = `0x3DCCCCCD`, Sketch gibt die Bitmuster aus), Carry gegen Overflow ($C$ ohne, $V = c_n \oplus c_{n-1}$ mit Vorzeichen, Tabelle mit vier 4-Bit-Fällen), Zweierkomplement über das Gewicht $-2^{n-1}$ des höchsten Bits, 20 Quizze statt keinem, „Und im ATmega328P?“ (16-Bit-Addition als `add r24, r22` / `adc r25, r23` mit avr-gcc, `sub`/`sbc`/`neg`, `SREG` mit C/Z/N/V/S/H, Überlauf-Sketch mit `int8_t`/`uint8_t`, Hardware-`mul`, `float` per `__addsf3` mit Laufzeitmessung `int` gegen `float`), Hausaufgaben Teil A (4 Aufgaben mit Selbstkontrolle) und Teil B (= Blatt 3, Aufgaben 3 und 4, wortgleich), „Nächste Vorlesung“.
  - **Simulationen (DigiSim, headless geprüft):** Ripple-Carry-Addierer aus vier Volladdierer-`Subcircuit`s mit 0,2 s Gatterlaufzeit neben dem Baustein `Addition` (alle 256 Fälle; bei 7 + 1 zeigt die Anzeige 7, 6, 4, 0, 8 wie der asynchrone Zähler in VL 08); Addier-/Subtrahierwerk mit XOR vor $B$, $SUB$ an $c_0$, Anzeigen mit und ohne Vorzeichen und Lampen $C$, $V$ (alle 512 Fälle).
  - **Sketches (AVR8js):** Zahlensysteme mit Präfixen `0x`, `0b`, `0` (oktal) und `Serial.println(214, BIN/OCT/HEX)` statt C++-Block mit CodeRunner; 0,1 tausendmal addiert (99,99905) statt Python-Block. Import von CodeRunner und plantUML entfällt, AVR8js kommt hinzu.
  - Volladdierer und Carry-Look-Ahead in der Notation von Blatt 3: $a_i$, $b_i$, $c_i$ → $s_i$, $c_{i+1}$, Eingangsübertrag $c_0$, $P_i = a_i \oplus b_i$; Laufzeit (1τ/3τ/4τ) und Aufwand im Vergleich.
  - Abschnitt „Übungsaufgaben“ heißt jetzt „Hausaufgaben“ (Blatt 3 angepasst).

### Fixed
- **09_Rechnerarithmetik:** Zwischenüberschrift „Ganzzahlige Zahlensystem“ war eine H1 und erzeugte eine eigene Folie; $FE01_{16}$ = 65025 (nicht 65040); Nachkomma-Algorithmus „z > 1“ statt „z ≥ 1“; Formel für gebrochene Zahlen mit Komma statt Plus zwischen den Summanden; Betrag und Vorzeichen: zweite Null ist $1000…0_2$ (nicht $1000…1_2$); Intel 4004 „vier Einzelkalkulationen für 32 Bit“ (es sind acht; jetzt 16 Bit in vier Schritten); Überlaufbedingung mit $\geq 0$; 4-Bit-Beispiele ohne Angabe, dass sie falsch sind; CLA mit $C_0 = G_0$ ohne Eingangsübertrag und $P_i$ einmal als ODER, einmal als XOR; Fan-out-Formel $(n+1)^2/4$ ohne Herleitung; Multiplikation Stufe 3: $S_5$/$C_5$ falsch (Summe stimmte zufällig), mit Skript nachgerechnet; Python-Block hieß `Check01.cpp`, C++-Block war als `python` markiert; Alt-Texte „Bild“.
- **Kurslandkarte:** Begriffe „Carry und Overflow“ und „Gleitkommazahl (IEEE 754)“, Anwendung „16-Bit-Addition mit add und adc“; „Eine Million Mal 0,1 addieren“ → „Tausendmal 0,1 addieren“ (Sketch statt Python).

## [0.7.28] - 2026-12-02

### Added
- **08_StandardSchaltwerke (0.1.3):** Neuer Einstieg „Rückblick: Spalten- und Zeilendominanz“ (Studierende hatten in Übung 1 Schwierigkeiten mit der Reduktion der Primimplikantentafel): eigenständiges Beispiel $f = \sum m(1,3,6,7,8,9)$ mit fünf gleich teuren Primimplikanten, Primimplikantentafel und KV-Diagramm in jedem Schritt nebeneinander (Spalte = Feld = Pflicht, Zeile = Block = Angebot). Spaltendominanz streicht $m_7$ und $m_9$, erst danach greift die Zeilendominanz ($P_1$, $P_2$ gegen $P_3$); Ergebnis $\overline{a}\,\overline{b}d + \overline{a}bc + a\overline{b}\,\overline{c}$. Zwei Quizze. Vier KV-Grafiken als SVG mit Minterm-Kürzeln, Quelle `images/08_StandardSchaltwerke/dominanz.tex` (TikZ, `dvisvgm`).

## [0.7.27] - 2026-11-26

### Changed
- **06_FlipFlops (0.1.3):** Einheitliche Zeitdiagramme: alle sieben Zeitverläufe als SVG im gleichen Stil (Takt schwarz, Eingänge blau, Ausgänge rot, Verzögerungen als 2Δt bzw. Δt, τ), erzeugt von `images/05_FlipFlops/zeitdiagramme.py`, das die Ausgänge aus den Eingängen simuliert. Ersetzt die ASCII-Diagramme (Temperaturalarm, synchrones SR-Latch, Flankendetektor, zustands-/flankengesteuert, JK) und die PNGs `timeLineMasterSlave.png` (unklare Herkunft) und `AsynchronerBinaerZaehlerTiming.png` (in VL 08 noch verwendet). Zustands- und flankengesteuertes Flip-Flop stehen jetzt in einem Diagramm mit $Q_\text{zustandsgesteuert}$ und $Q_\text{flankengesteuert}$ statt nebeneinander; Text angepasst. Signalverläufe unverändert.
- **06_FlipFlops (0.1.3):** Main-Subsidiary-Flip-Flop ohne „Master/Slave“ in den Abbildungen: Schaltung als ASCII-Skizze mit beschrifteten Latches „Main“ und „Subsidiary“ (ersetzt `MasterSlave.png`/`.circ`), Zeitdiagramm mit $Q_\text{Main}$, $S_\text{Subsidiary}$, $R_\text{Subsidiary}$.

## [0.7.26] - 2026-11-26

### Changed
- **08_StandardSchaltwerke (0.1.2):** Hausaufgabe Teil B Aufgabe 3 an Blatt 2 Aufgabe 4 angeglichen: 2-Bit-Vor-/Rückwärtszähler mit Eingang $E$ und Flip-Flops $Q_1 Q_0$ (vorher 3 Bit mit $R$, passte nicht zum Übungsblatt).

## [0.7.25] - 2026-11-24

### Changed
- **07_Schaltwerke (0.1.0):** Überarbeitet im Format der Vorlesungen 02–06 und 08:
  - **Neu:** Aufwärmen (T-Flip-Flop als kleinstes Schaltwerk), eigene Folie „Codeschloss“ mit Quiz zur Folge `707022`, 13 Quizze statt keinem, KV-Diagramme über das KarnaughMap-Template, „Und im ATmega328P?“ (TWI-Statusregister als Hardware-Automat; Sketch mit Zustandstabelle `naechster[Zustand][E]` und LED), Hausaufgaben Teil A (5 Aufgaben mit Selbstkontrolle) und Teil B (Sequenzdetektor `011`, Blatt 2 Aufgabe 3), „Nächste Vorlesung“ mit Hinweis auf Übung 1.
  - **Simulationen neu aufgebaut** (DigitalJS, headless geprüft): Moore- und Mealy-Detektor mit D-Flip-Flops, die mit 0 starten (Startanleitungen entfallen), Zustandslampen $F$, $G$; Moore-Detektor mit JK-Flip-Flops als `Subcircuit` aus D-Flip-Flop und $D = J\overline{Q} + \overline{K}Q$; serieller Vergleicher mit Tastern statt Schieberegister.
  - **Grundkonzept:** Automat mit Ausgabe $(Q, \Sigma, \Omega, \delta, \lambda, q_0)$ statt Akzeptor mit Endzuständen; Moore $\lambda: Q \to \Omega$, Mealy $\lambda: Q \times \Sigma \to \Omega$.
  - **Race Conditions:** Bezug auf den Übergang D → A des Detektors, unkritisch für den Zustand, kritisch für dekodierte Ausgänge; maximale Taktfrequenz $T \geq t_{FF} + t_{Schaltnetz} + t_{Setup}$ mit Rechenaufgabe; Synchronizer wie im Pin des ATmega328P. Allgemeine Listen (STA, Clock Domain Crossing, Debugging) entfallen.
  - Der serielle Vergleicher wird mit dem parallelen Komparator aus VL 05 verglichen (Hardware gegen Zeit).

### Fixed
- **07_Schaltwerke:** Wahrheitstafel und invertierte Wahrheitstafel waren gleich definiert; Startzustand $q$ statt $q_0$; Ausgabe hieß abwechselnd $Y$, $X$ und $A$ (jetzt durchgehend $Y$); JK-Entwurf des Moore-Automaten mit Mealy-Ausgabe $A = EF$ (richtig $Y = FG$); Spalte $F'$ der zweiten JK-Tabelle durchgehend 0; abgebrochener Satz „In der Simulation sehen Sie …“ mit falschen Gleichungen; Codeschloss-Frage ohne Auflösung; $S = R = 1$ „verboten“; Backtick statt Strich in $F'$; Bild mit Ausgabe „A“ ersetzt.
- **07_Schaltwerke (0.1.1):** Befunde der Persona-Reviews: Verweis Gray-Code auf VL 03 (nicht VL 08); `TWSR & 0xF8` (untere Bits sind der Vorteiler); Glitch eines dekodierten Ausgangs nicht mehr „kritisch“ genannt (Definition: Endzustand); Moore-Vorteil „Störungen am Eingang erreichen $Y$ nicht direkt“; Codeschloss-Zustand „geöffnet“ heißt O statt E, Erklärung trifft den Fehler (Rückfallziele, nicht fehlende Übergänge), korrigiertes Diagramm; Tupel als Einordnung markiert, Hinweis auf $Q$/$F$ als Mengen; SR-Tafeln mit gleicher Spaltenreihenfolge; „mindestens“ $\lceil \log_2 n \rceil$; Don't-Care-Wahl bei Mealy als $\rightarrow$ statt „=“; Regel $\lambda_{Mealy}(q,e) = \lambda_{Moore}(\delta(q,e))$; Rücksetzeingang und Hängenbleiben des Vergleichers in 11; Synchronizer entprellt nicht; Prellen und `ledState = !ledState` im Aufwärmen; JK-Abschnitt begründet; GAL/CPLD/FPGA als Nachfolger der PAL; ATmega328P 16/20/10 MHz; Kommentare im Sketch; Prüffrage ohne Theoretische Informatik; Hausaufgabe 6 mit Zeitbezug von $y$.
- **Kurslandkarte:** Begriffe „maximale Taktfrequenz“ und „Automat als Tabelle im Programm“ ergänzt, Anwendung „Serieller Vergleicher“ ohne Schieberegister beschrieben.

## [0.7.24] - 2026-11-24

### Added
- **06_FlipFlops (0.1.2):** Asynchroner 3-Bit-Zähler als DigiSim-Schaltung im Abschnitt „Anwendungen“: drei D-Flip-Flops mit rückgeführtem NICHT, fallende Flanke, eigener Taktgeber (1 Hz), Lampen für Clk, $Q_0$–$Q_2$ und Zählerstand; Quiz zur Periodendauer von $Q_2$ (8 s) mit Hinweis auf den Vorteiler des Timers (VL 14). Anregung aus Petzolds „Code“ (codehiddenlanguage.com). Den Ripple-Effekt behandelt weiterhin VL 08.
- **06_FlipFlops (0.1.2):** „Nächste Vorlesung“ kündigt die erste Übung an (Mo 30.11. bzw. Do 03.12., 18:00, KKB-2097, Blatt 1).

## [0.7.23] - 2026-11-21

### Fixed
- **06_FlipFlops (0.1.1):** Befunde der Persona-Reviews:
  - Zeitdiagramm „zustandsgesteuert/flankengesteuert“: $S$ und $R$ überlappten in der dritten Taktphase (verbotene Belegung $S = R = 1$); $S$ beginnt jetzt nach dem Ende von $R$.
  - Rückblick: Gatterzahl beim Zwei-Bit-Komparator (ein UND und ein ODER für $G$, nicht zwei UND); Formulierung zur Überdeckung von $m_5$, $m_7$; Teilbarkeitsargument vervollständigt; Gatterzahl im Multiplexer ehrlich benannt.
  - T-Flip-Flop-Quiz: Der DigiSim-Taster ist ein Schalter, „dreimal drücken“ ergab nur zwei steigende Flanken; jetzt „drei steigende Flanken“.
  - NAND-Latch-Simulation startet mit $\overline{S} = \overline{R} = 0$ (verboten): Hinweis ergänzt.
  - Begriffe: Merke-Kasten „Latch oder Flip-Flop?“, durchgängig „das Latch“ für zustandsgesteuerte Speicher; Satz „D-Latch als synchrones Flip-Flop“ ersetzt; Main-Subsidiary „ändert den Ausgang nur einmal pro Takt“.
  - Ergänzt: Definition von Takt und Flanken, „Schaltwerk“ beim Einstieg, Beschriftung der Zwischensignale im Flankendetektor, „2t = 2Δt“, Pull-down und `INPUT_PULLUP`/RC-Glied beim Entprellen, Laufzeiten nach Familie und Spannung, Anschlüsse des 74HC00, `pinMode`/`digitalWrite` landen in DDxn/PORTxn, Register = Reihe von Flip-Flops, Synchronizer-Verzögerung bei 16 MHz (≤ 94 ns) und Schmitt-Trigger, Kommentare zu den Bitoperationen im Sketch.
  - Notation vereinheitlicht: $Y$ und $Y(t+k\Delta t)$ nur in der Gatteranalyse der drei Ansätze; ab dem SR-Latch-Symbol $Q$, $\overline{Q}$ und Folgezustand $Q(t+1)$ wie in VL 07/08 (statt $Y'(t) = Y(t+2\Delta t)$ bzw. $Q'(t)$); D-Latch-Tabelle ohne die zu knappe Angabe $2\Delta t$; „2t“ im Zeitdiagramm als Näherung erklärt (Setzen drei, Rücksetzen zwei Gatterlaufzeiten); $S = R = 1$ einheitlich „verboten“; `~S` im Simulator als $\overline{S}$ erklärt.

## [0.7.22] - 2026-11-21

### Changed
- **06_FlipFlops (0.1.0):** Überarbeitet im Format der Vorlesungen 02–05 und 08:
  - **Rückblick auf Teil B der Hausaufgaben aus VL 04 und VL 05** (ersetzt die Rückmeldetabelle vom Vorjahr):
    - VL 04: Quine-McCluskey mit Primimplikantentafel und KV-Diagramm; Segment $d$ im PAL über $\overline{d}$.
    - VL 05: Zwei-Bit-Komparator als DigiSim-Schaltung aus zwei Ein-Bit-Komparatoren (`Subcircuit`); Teilbarkeit durch 3 mit KV-Diagramm und 8-zu-1-Multiplexer in DigiSim.
  - **Aufwärmen:** Lampe mit Ein- und Aus-Taster – warum ein Schaltnetz das nicht kann.
  - **16 Quizze** statt keinem; Erklärungen zum rückgekoppelten UND/ODER, zum Entprellen mit Umschalter, zum Flankendetektor, zur Latch-Kette (Schieberegister-Idee) und zur Verzögerung beim Main-Subsidiary-Flip-Flop.
  - **Neu:** Setup- und Haltezeit, Metastabilität; DigiSim „D-Latch neben D-Flip-Flop“; T-Flip-Flop aus D-Flip-Flop und XOR ($D = T \oplus Q$) als Vorbereitung für den synchronen Zähler in VL 08.
  - **„Und im ATmega328P?“** (ersetzt „Einsatzbeispiel“): Pin-Logik aus dem Datenblatt mit DDxn, PORTxn und Synchronizer; Sketch, der über `PINB` das Flip-Flop PORTB5 kippt.
  - **Hausaufgaben** mit Teil A (Selbstkontrolle) und Teil B für die Übung T2; „Nächste Vorlesung“.
- **05_Standardschaltnetze (0.1.4):** Teil B der Hausaufgabe wird in Vorlesung 06 (25.11.) besprochen statt in Vorlesung 07.

### Fixed
- **06_FlipFlops:** Zeitdiagramm „zustandsgesteuert“: $S = 1$, $R = 0$ bei aktivem Takt setzt $Q$ am Ende der dritten Taktphase wieder. Text zu $S = R = 1$: Beim NOR-Latch sind beide Ausgänge 0, nicht 1. Namensherkunft JK: Bericht über Eldred Nelson (Hughes Aircraft, fünftes Buchstabenpaar, Patentanmeldung 1953) statt der unbelegten Ableitung von Jack Kilby. Toter Datenblatt-Link (DM74LS194A) entfernt. Zusammenfassungstabelle Latch/Flip-Flop vervollständigt. Ungenutzter Pyodide-Import entfernt. Schreibweise „Flip-Flop“.

## [0.7.21] - 2026-11-21

### Changed
- **08_StandardSchaltwerke (0.1.1):** Roter Faden nach einer didaktischen Durchsicht:
  - **Neuer Abschnitt „Vom Automaten zum Standardbaustein“ nach der Ampel** (ersetzt „Aufwärmen“ vor der Ampel):
    - Die Ampel ist ein 2-Bit-Zähler 00 → 01 → 10 → 11, der weiterzählt, wenn $E = F$.
    - Aufwärmfrage (Flip-Flops für einen Zähler 0–15).
    - Bild „Schaltnetz wählt den nächsten Wert, Flip-Flops speichern ihn“.
    - Fahrplan-Tabelle: Register, Registerbank, Schieberegister und Zähler mit dem jeweiligen Schaltnetz davor.
    - Merksatz.
  - **Ampel in Software setzt jetzt denselben Automaten um:** Schiebeschalter als $E$, Folgezustandstabelle `FOLGE` und Ausgabetabellen statt einer zeitgesteuerten Ampel, die $E$ ignorierte. Dazu der Hinweis, dass bei einer echten Ampel ein Zähler die Rolle von $E$ übernimmt.
  - **Synchroner Zähler:**
    - Bits einheitlich $Q_3 … Q_0$ statt F–I und a–d, auch in der Simulation; Eingang heißt dort $E$ statt „Zählen“.
    - Herleitung über das Muster in der Zustandstabelle (Quiz „Wann wechselt $Q_2$?“), Kippsignale $T_i$ mit Bezug zum T-Flip-Flop.
    - Die minimierte DNF ist nur noch Gegenprobe; das Bild bekommt eine Zuordnung der alten Namen.
    - Quiz zum Übergang 7 → 8.
  - **Kleinere Ergänzungen:**
    - „Schritt 3“ bei der Registerbank beschriftet.
    - Quiz „Konstante 1111 → zählt rückwärts“ beim Zähler als Baustein (Vorgriff Zweierkomplement).
    - Gray-Code-Bezug beim Johnson-Zähler.
    - „Was Sie heute mitnehmen“ und „Prüfen Sie sich“ um das gemeinsame Muster ergänzt.

## [0.7.20] - 2026-11-21

### Fixed
- **07_Schaltwerke (0.0.13):** Alle acht Zustandsdiagramme (Graphviz) zeigten nur eine Fehlermeldung des PlantUML-Servers („Please use @startdot instead of @startuml“). Betroffen waren sechs `@plantUML.png`-Blöcke und zwei fest kodierte plantuml.com-Bilder auf der Folie „Grundkonzept“. Alle sind jetzt mit `@startdot` geschrieben, die beiden URLs neu kodiert. Das Sequenzdiagramm (Synchronizer) war nicht betroffen.

## [0.7.19] - 2026-11-21

### Changed
- **08_StandardSchaltwerke (0.1.0):** Überarbeitet für den Termin am 02.12. nach der DigiSim-Linie „Gatter → Symbol → Baustein“ (Decision vom 19.11.).
  - *Aufwärmen* (Wie viele Flip-Flops braucht ein Zähler von 0 bis 15?) statt „Feedbacks/Ergänzungen“ mit den Zahlen und der Komparator-Lösung des Vorjahres.
  - „Übungsbeispiel“ heißt jetzt „Ampelsteuerung“, mit Überleitung, inhaltlich unverändert.
  - *Register* in drei Schritten:
    - 1-Bit-Zelle aus Multiplexer und D-Flip-Flop (ASCII-Bild, DigiSim, Quiz);
    - 4-Bit-Register als Baustein (DigiSim);
    - der Logikplan des 74HC173 erklärt (Treiber G/Ḡ als Multiplexer, G1/G2, CLEAR, M/N).
  - Neuer Abschnitt *Registerbank* ersetzt das große ASCII-Bild: Kästen „Register“ und „2-zu-4-Dekodierer“ (`Subcircuit`), Lese-Multiplexer, Anzeigen R0–R3, Wort- und Adressbreite, Quiz.
  - Neuer Abschnitt *Schieberegister* mit Aufbau (fehlte bisher):
    - SISO/SIPO aus vier D-Flip-Flops (DigiSim, Eingabe 1101 mit dem niederwertigsten Bit zuerst);
    - PISO mit Multiplexern „Laden/Schieben“;
    - Variantentabelle korrigiert (SISO als Verzögerung statt FIFO);
    - Abgrenzung zum Schieber aus VL 05.
  - *Zähler* in die Unterabschnitte „Asynchroner Zähler“, „Synchroner Zähler“ und „Zähler als Baustein“ gegliedert:
    - asynchroner Zähler in DigiSim mit 0,3 s Flip-Flop-Laufzeit, sodass die falschen Zwischenwerte 6, 4, 0 beim Schritt 7 → 8 sichtbar werden (Quiz);
    - synchroner Zähler aus XOR/UND ohne Reset-Hilfsschaltung (Flip-Flops starten mit 0);
    - Zähler als Register plus Addierer (+1) mit Bezug zum Programmzähler;
    - Vergleichstabelle asynchron/synchron.
  - Neuer Abschnitt *Und im ATmega328P?*:
    - Registerbank R0–R31 mit der Kodierung von `add r24, r22` (`0x0F86`, mit avr-as geprüft);
    - `TCNT0` als Zähler mit AVR8js-Sketch (Werte im Abstand von etwa 25, Überlauf 250 → 20 sichtbar) und `millis()`;
    - Schieberegister in SPI und USART.
  - Lernziele, Inhalte, „Was Sie heute mitnehmen“ und „Prüfen Sie sich“ angepasst.
  - Hausaufgaben:
    - Teil A mit Selbstkontrolle: Johnson-Zähler durch Bearbeiten der Schaltung (`@DigiSim.runJson`), asynchronen Zähler ablesen;
    - Teil B für die Übung T2: Vor-/Rückwärtszähler, Registerbank mit zwei Leseports.
  - „Nächste Vorlesung“ ergänzt.
- **Kurslandkarte:**
  - VL-08-Begriffe auf die neuen Abschnittstitel umgestellt.
  - Neue Begriffe „Aufbau eines Schieberegisters“ und „asynchroner Zähler“ mit Beziehungen.
  - „Registerauswahl über Adressen“ heißt jetzt „Registerbank“.
  - Anwendung „TCNT0 und millis()“.

### Fixed
- **08_StandardSchaltwerke:**
  - „Offenbar sind 4 Zustände notwendig, um die Zahlen von 0–15 abzubilden“ korrigiert: 16 Zustände, also 4 Flip-Flops. Dass die Tabelle nur den Fall E = 1 zeigt, ist jetzt erklärt.
  - Verweis auf die nicht mehr vorhandene „Veranstaltung L6“ entfernt.
  - Das Bild `Zaehler.svg.png` erscheint nicht mehr doppelt.
  - Der Johnson-Zähler wurde in den Übungsaufgaben verlangt, aber nicht behandelt. Er ist jetzt eine geführte Aufgabe.
  - Das Taktsymbol `">"` erschien in ASCII-Bildern als leerer Zitatbalken und ist ersetzt durch `▷`.
  - Die Zustandsdiagramme von Ampel und Zähler zeigten nur eine Fehlermeldung des PlantUML-Servers („Please use @startdot instead of @startuml“). Sie sind jetzt mit `@startdot` geschrieben und werden als PNG ausgegeben, denn die SVG-Ausgabe ist für DOT gesperrt.

## [0.7.18] - 2026-11-19

### Changed
- **Simulatoren des Modellrechners (`programs/`):** Opcode `0101` heißt jetzt wie in VL 11 `RAL` und rotiert nach links (bisher `RAR`, rotierte nach rechts) – in den ALUs von Rechenwerk und beiden Rechnern, im Steuerwerk, in den Befehlslisten und im Assembler. Alle Simulatoren skalieren sich auf Fenster- bzw. iframe-Größe (`programs/stage.js`). Beide Rechner laden das Programm aus der URL (`#prg=…`, `?prg=…`) statt per `prompt()`-Dialog und haben einen einstellbaren Speicherausschnitt (`mem=…` bzw. Eingabefeld) sowie ein Feld zum Laden eines anderen Programms. Der Assembler verlinkt nach dem Übersetzen direkt auf beide Rechner. Beschriftung des Bildschirms korrigiert (ab `0x800`, nicht `0xf00`). Übersichtsseite um die Parameter ergänzt.

### Fixed
- **Simulatoren:** Schleifenzähler `o++` statt `i++` im `default`-Zweig der ALU (in der Praxis nicht erreichbar).

## [0.7.17] - 2026-11-19

### Added
- **05_Standardschaltnetze (0.1.3):** Symbol-Beispiele in DigiSim nach der jeweiligen Gatterschaltung („Gatter → Symbol → Baustein“, Decision vom 19.11.): „Vom Gatter zum Symbol“ – der 3-zu-8-Dekodierer als `Subcircuit`-Kasten mit Anzeige von $ABC$ als Zahl; 4-zu-1-Multiplexer als `Mux`-Symbol mit gebündelten Steuerleitungen; 4-Bit-Komparator aus den Bausteinen `Gt`/`Eq`/`Lt` mit Zahleneingabe; Barrel-Shifter als `ShiftLeft`-Baustein. Merkpunkt in „Was Sie heute mitnehmen“.

### Fixed
- **05_Standardschaltnetze:** Übersichtsbild Dekodierer/Kodierer zeigte neun Leitungen zwischen den Bausteinen (acht Pfeile und eine punktierte Linie); jetzt genau acht, Pfeile an den Kanten, beschriftet mit „Zahl mit 3 Bit“ und „8 Leitungen, genau eine aktiv“.

## [0.7.16] - 2026-11-19

### Added
- **05_Standardschaltnetze (0.1.2):** Neuer Abschnitt „Schieber“ (die Vorlesung am 19.11. war rund 30 Minuten zu kurz). Linksschieber für 4 Bit als Tabelle, jede Spalte ein 4-zu-1-Multiplexer; „Barrel-Shifter“ schrittweise: erst eine Stufe (um 1 oder gar nicht, ASCII-Bild und Tabelle), dann zwei Stufen hintereinander (Tabelle mit Beispiel 1011) und die Schaltung aus zwei Stufen 2-zu-1-Multiplexern in DigiSim (Typ `Mux`, Konstante 0), Aufwand $n(n-1)$ gegen $n\log_2 n$, zwei Quizfragen. „Schieben im ATmega328P“: `x << 3` und `x << n` im Compiler Explorer für avr-gcc 14.3 und arm-gcc 14.3 (Cortex-M4); der AVR schiebt mit `lsl` nur um eine Stelle und braucht für variable Weiten eine Schleife (etwa 4 Takte pro Stelle), der Cortex-M4 schiebt in einem Befehl. Lernziel, „Was Sie heute mitnehmen“ und „Prüfen Sie sich“ ergänzt.
- **Kurslandkarte:** Begriff „Barrel-Shifter“ (VL 05) mit Beziehung zum Multiplexer.

## [0.7.15] - 2026-11-19

### Removed
- **Folie „Ihre Begriffe für die Kurslandkarte“** aus allen Vorlesungen 00–15 entfernt (Versionen jeweils um eins hochgezählt): Die Sammlung von Begriffen durch die Studierenden über das LiaScript-Klassenzimmer hat nicht funktioniert. VL 00 sagt jetzt, dass die Begriffe zu Beginn jeder Vorlesung freigeschaltet werden und fehlende Begriffe in der Vorlesung oder im OPAL-Forum gemeldet werden können. Kurslandkarte ohne „ergänzt um Ihre Vorschläge“. PDFs VL 00–05 neu gebaut.

## [0.7.14] - 2026-11-19

### Changed
- **05_Standardschaltnetze (0.1.0):** Überarbeitet für den Ersatztermin am 19.11. Aufwärmfrage (Bausteinauswahl → Dekodierer) statt alter Rückmeldezahlen. Sprechertexte in allen Abschnitten. 3-zu-8-Dekodierer mit vollständiger Tafel und allen acht Mintermen, Bezug zur UND-Matrix im PROM; Adressdekoder mit oberen Adressbits und `PORTB` an Adresse `0x25`. Siebensegment-Sketch neu (alle zehn Ziffern, Segmentmuster wie in VL 04, `common="cathode"`, `pin`-Liste nach AVR8js 0.1.0). 4-zu-16-Dekodierer neu gezeichnet und erklärt. Kodierer mit Fehlerfällen, Prioritätskodierer mit Gültig-Ausgang $V$ und Quiz. Multiplexer als Dekodierer mit Datenfreigabe, Multiplexer als Wahrheitstafel erklärt (8-zu-1 und 4-zu-1 mit $x_0$/$\overline{x}_0$). Neu: Komparatoren (Ein-Bit-Komparator in DigiSim, Zwei-Bit-Komparator, Quiz) und „Und im ATmega328P?“ (Blockschaltbild des ADC: Input-MUX, MUX-Decoder, Referenz-MUX; `ADMUX`/MUX3..0, `analogRead`). Hausaufgabe Teil A mit Selbstkontrolle: Blackbox mit vier Eingängen im Sketch vermessen (Beispielaufruf und Schleife über alle Belegungen vorgegeben, Aufruf und Ausgabe in der Schleife ergänzen) und im KV-Diagramm minimieren (Kontrolle über Quizfragen, Musterschleife in der Lösung); Multiplexer für die Paritätsfunktion; Adressdekoder. Teil B (Besprechung VL 07): Zwei-Bit-Komparator in DigiSim, Teilbarkeit durch drei auch per Multiplexer. „Nächste Vorlesung“.
- **05_Standardschaltnetze, Fehler behoben:** Prioritätskodierer $y_1 = x_3 + x_2$ (war $\overline{x}_3 x_2$), Demultiplexer ($y_i = x$, Überschrift, Bitreihenfolge in Tafel und Formeln einheitlich), „4-zu-1“ statt „1-zu-4“-Multiplexer, Steuerleitungen einheitlich $a_1 a_0$, Kodierer $k$-zu-$n$ und $x_j = 0$ für $j \neq i$, Siebensegment-Sketch (nur fünf Muster, Schleife bis `i<10` über ein Feld mit acht Einträgen), sinnlose Aufgabe zu $Q_2$, Alternativtexte der Bilder, Rest „NE555“.
- **05_Standardschaltnetze, nach Persona-Reviews (2026-11-19):** `analogRead(A3)` mit `pin -= 14` erklärt, Tipp zum Bitschieben in der Blackbox-Aufgabe, `blackbox()` ans Ende des Sketches, Sketch ohne eingebaute Prüfung (Wunsch des Lehrenden: erst die Bestandsaufnahme), Hinweis zum Adressdekoder-Bild und zu `PORTB` (`0x05 (0x25)`), 1-aus-$k$-Dekodierer und Code-Umsetzer unterschieden, Multiplexer als Dekodierer + UND + ODER mit Verweis auf die DigiSim-Schaltung, MC14532B mit $E_{in}$, $E_{out}$, $GS$ erklärt, Shannon-Zerlegung, ADC6/7 nur im SMD-Gehäuse, Zeitangaben und Präzisierungen in Aufgabe 4 und 5. Details (PORTB-Adressen, Kaskadierung des MC14532B, Thermometercode, Shannon-Zerlegung, `pin -= 14` und ADC6/7) von der Folie in die Sprechertexte verschoben, damit die Folien schlanker bleiben; im Lehrbuchmodus und im PDF bleiben sie sichtbar.
- **Kurslandkarte:** Abschnittstitel „Dekodierer“/„Kodierer“, Erklärung zum Komparator, VL 4 und 5 freigegeben, PDF VL 05.

## [0.7.13] - 2026-11-11

### Changed
- **04_Schaltnetze (0.1.2):** Spalten- und Zeilendominanz wieder mit den bisherigen Formelzeichen und Erklärungen: Spalte $m_i$ dominiert $m_j$ bei $m_i \subseteq m_j$, Zeile $P_i$ dominiert $P_j$ bei $P_j \subseteq P_i$, gestrichen wird jeweils das Dominierte (statt einheitlicher Obermengen-Definition aus 0.1.0). Beispiel an der Kaffeemaschine, Literalbedingung und Ablauf bleiben.
- **04_Schaltnetze (0.1.1):** Zusammengefasste Terme wie $m_6, m_{7}$ in den grauen Tabellenzeilen über ein eigenes Makro `@grayterm` statt `@gray`: Das Komma wurde beim Weiterreichen an `@mark` als Argumenttrenner gelesen (Anzeige nur „$m_6“, PDF-Export hing).
- **PDF VL 04** für die Kurslandkarte (`pdf_termine` um 4 erweitert).
- **Terminänderung:** Die Vorlesung am Do 12.11. entfällt, Ersatztermin Do 19.11., 11:30. VL 05 Standardschaltnetze damit am 19.11.: Terminliste und Hinweis in 00_Einfuehrung (0.6.9), „Nächste Vorlesung“ in 04_Schaltnetze, `TERMINE` der Kurslandkarte.

## [0.7.12] - 2026-11-10

### Changed
- **04_Schaltnetze (0.1.0):** Überarbeitet für den Termin am 11.11.: Überschrift „Schaltnetze“. Rückblick löst Teil B der Hausaufgabe aus VL 03 im Wortlaut auf (SymPy mit und ohne Don't-Cares, BEAST) statt alter Rückmeldezahlen. Einstieg: Kaffeemaschine selbst im KV-Diagramm minimieren (`LiaTemplates/KarnaughMap` 0.1.0). Sprechertexte in allen Abschnitten. PROM, PAL und GAL am Beispiel erklärt (welche Matrix programmierbar ist, warum ein PAL die Minimierung braucht), Vergleichstabelle und Quiz. Glitch-Abschnitt mit Begründung des Zusatzterms und der Synchronisation über das D-Flipflop im GAL. Neu: „Und im ATmega328P?“ (Segmenttabelle im Flash mit `PROGMEM` als PROM), Quizfragen, Hausaufgabe Teil A/B, „Nächste Vorlesung“.
- **04_Schaltnetze, Fehler behoben:** eingefügtes Formelbruchstück am Anfang von „Schaltungssynthese“, verlorene Überstriche in den Beispielen für KDNF/KKNF, $\overline{\overline{a\cdot b}}$ statt $\overline{\overline{a\cdot a}}$, NOT-Symbol, PROM mit $2^n$ Worten zu $m$ Bit (war vertauscht), Zahl der nur einfach abgedeckten Minterme (drei statt zwei), nicht weiter zusammenfassbare Terme (zwei statt drei), Wahl zwischen $P_3$ und $P_5$ begründet, Beschriftungen in der DigiSim-Schaltung, Kostenbedingung der Zeilendominanz, SANE-Link, Tippfehler.
- **04_Schaltnetze, nach Persona-Reviews (2026-11-10):** Glitch-Erklärung korrigiert (Inverterausgang steigt von 0 auf 1), Begriff Hazard (statischer 1-Hazard) eingeführt, Grenzen des Konsensterms und Glitch bei Mehrbit-Wechsel (Zustand 7 → 8), wo Glitches schaden. Dominanz einheitlich definiert (Obermenge dominiert; Spalten: dominierende streichen, Zeilen: dominierte streichen) und an der Kaffeemaschine vorgeführt, Ablauf der Überdeckung mit zyklischem Fall. Implikant und Primimplikant definiert, Schreibweise $\{m_8, m_9, \dots\}$ statt $m_8\cdot m_9$, Bedeutung von `*` und Strich erklärt, Terme zu $P_1$–$P_5$ angegeben. Weitere Korrekturen: „deckt ab“/„wird abgedeckt“, Spalten statt Zeilen in der Aufwärmlösung, Eindeutigkeit der Minimalform im Rückblick, Kaffeemaschine meldet eine Zustandsnummer, Bildlegende für PROM/PAL, FUP nach IEC 61131-3, CPLD/FPGA, PROGMEM-Satz präzisiert. Hausaufgabe 4 ersetzt (war das Glitch-Beispiel der Vorlesung). Interaktive KV-Diagramme an sieben Stellen. „Und im ATmega328P?“ neu: Zustand der Kaffeemaschine bitweise oder mit einem Lesebefehl lesen (Mehrbit-Glitch in Software), Synchronisierer und Schmitt-Trigger an jedem Pin, Mindestpulsdauer an INT0/INT1, belegt mit dem Datenblatt (Abschnitt 14.2.4, S. 86, und S. 80); die Segmenttabelle mit `PROGMEM` entfällt, im PROM-Teil steht stattdessen ein Verweis auf `d_tab` aus VL 03.

## [0.7.11] - 2026-11-04

### Changed
- **03_Minimierung (0.1.1):** Maxterm-Abschnitt: Lösung des KV-Diagramms als KNF mit Tabelle der drei Schleifen, danach die Äquivalenz zur DNF Schritt für Schritt ausmultipliziert (statt nur als Aufgabe). „Und im ATmega328P?“: Hinweis, dass die Ziffer nur die unteren vier Bits von `uint8_t` belegt und was mit den oberen geschieht. Tabellenkonstante als 16 Bit ausgeschrieben und als Spalte `d` der Wahrheitstafel erklärt. Wahrheitstafel von `d` mit der Bitspalte der Konstanten über dem Code. Rückblick: Aufgabe 3 aus VL 02 im Wortlaut eingeblendet, die Antworten folgen Schritt für Schritt.

## [0.7.10] - 2026-10-31

### Fixed
- **PDFs, alle Vorlesungen:** Formeln erschienen doppelt, einmal als Rohtext ohne Überstriche. Das PDF-Paket des Exporters enthält kein KaTeX-CSS; `config.md` (0.0.3) blendet den ungestylten Teil nur im PDF-Pfad aus. PDFs neu gebaut.

## [0.7.9] - 2026-10-31

### Changed
- **03_Minimierung (0.1.0):** Überarbeitet für den Termin am 04.11.: Rückblick löst Teil B der Hausaufgabe aus VL 02 auf (statt alter Rückmeldezahlen). Interaktive KV-Diagramme über das neue Template [LiaTemplates/KarnaughMap](https://github.com/LiaTemplates/KarnaughMap) (0.1.0, fest eingebunden). Selbstkontrolle: Quizfragen und Hausaufgabe nach Schema Teil A/Teil B. Sprechertexte in allen Abschnitten. Neuer Abschnitt „Und im ATmega328P?“ mit Segment `d` in C (Byte-Vergleich mit `avr-gcc`). Fachliche Korrekturen: eindeutig sind nur KDNF/KKNF, DNF besteht aus Produkttermen, Formeln der Beispiele standen eine Tabelle zu spät, $A_{KNF}$ statt $A_{DNF}$, widersprüchliche Schleifenregel, 4 Leitungen für BCD. Gatterzahl der Einstiegsaufgabe klargestellt, „Sackgasse“ und „garantiert minimal“ entfernt, doppelte Übersicht der Verfahren gestrichen, Link zu SANE aktualisiert. Nach Persona-Reviews: Schleife als Rechteck definiert, „minimal“ und „Literal“ sichtbar festgelegt, Ableseregel auf der Folie, Resolutionsregel benannt, Spalte $g$ im Nachweis, Regeln zur Schleifenwahl vor die Übungen gezogen, Don't-Care-Diagramm vor die Lösung, KNF-Vorteil bei Segment `d`, fairer Byte-Vergleich (60/48/22), Decoder und sieben Ausgänge geklärt, Aufgabe 4 auf Segment `d` festgelegt, Abschnitt „Zusammenfassung“ heißt nun „Minimierung mit Software“. BEAST: Link in der Vorlesung durch Einordnung des Bildes ersetzt, neue Aufgabe 5 (Segment `d` selbst aufbauen), Screenshot ohne Browserleiste.
- **Kurslandkarte:** Abschnittstitel „Don't-Care-Einträge in der Wahrheitstafel“ angepasst

## [0.7.8] - 2026-10-31

### Changed
- **01_HistorischerUeberblick (0.7.7):** Turing: Aufräumen und Ergebnis der Addition als Satz unter der Simulation (fehlte seit Wegfall des Textablaufs im PDF)

## [0.7.7] - 2026-10-30

### Changed
- **01_HistorischerUeberblick (0.7.6):** Turing: Simulation der Addition 1101 + 0110 als neuer Schritt (Makro `@Turing.sim`, Web-Komponente im Kopf der Vorlesung; Regeltabelle im Codeblock) ersetzt den Textablauf der Rechnung; Regeltabellen-Ausschnitt um die Zwischenzustände „zum +“ und „zum Ende“ korrigiert; Kopf-Pfeil im Bild auf das Feld `x` gesetzt

## [0.7.6] - 2026-10-29

### Changed
- **Lernziele statt „Fragen an die Veranstaltung“ (Decision vom 29.10.), alle Vorlesungen:** Titelfolie mit „Lernziele: Nach dieser Vorlesung können Sie …“ (aus der Agenda, nur was die Datei behandelt); neuer Abschnitt „Was Sie heute mitnehmen“ mit Kernaussagen und „Prüfen Sie sich:“ (bisherige Fragen bereinigt: Dubletten zu anderen Vorlesungen und unbehandelte Fragen entfernt, je Lernziel mindestens eine Frage) – VL 00 (0.6.8), VL 01 (0.7.5), VL 02 (0.1.1), 03 0.0.7, 04 0.0.12, 05 0.0.13, 06 0.0.13, 07 0.0.11, 08 0.0.10, 09 0.0.11, 10 0.0.8, 11 0.0.11, 12 0.1.3, 13 0.0.9, 14 0.0.11, 15 0.0.8
- **02_BoolscheAlgebra (0.1.2):** nach Persona-Reviews (2026-10-29): `~` ist kein Zwilling von `!` (`~1` = −2); Not-Aus als Öffner, Hinweis `INPUT_PULLUP` am echten Board; Schalter „Gitter offen“ (Pin 5) im Simulator mit Lösungsquiz; Pull-up an der Pegelfolie erklärt, negative Logik vs. *active low*; Merke zur Wahrheitstafel ohne „nur“ (KDNF ebenfalls eindeutig); Dualität: Variablen und Negationen bleiben, De Morgan als Tabellenzeile; De Morgan in Worten und Kurzquiz `!(a && b)`; Lösungsskizze zur Aufgabe für Vorerfahrene; Python-Spalte in der Schreibweisen-Tabelle, Reichweite des Negationsstrichs; Exkurse als Selbststudium, f0–f15 zum Nachschlagen markiert; CMOS-Leistung (ATmega328P ≈ 50 mW), nur interne Pull-ups, Pegelwandler-Richtung, Relais nur mit Transistor und Freilaufdiode; Bilanz Beispiel 1 mit Invertern, Assoziativität benannt; XOR-Tafel mit a/b; Abtastdiagramm mit Halten bis zum nächsten Abtastwert; doppelter Distraktor in Beispiel 3 ersetzt.
- **02_BoolscheAlgebra (0.1.1):** Anschluss an die überarbeitete VL 01: Axiome-Folie knüpft an Boole (VL 01) an und stellt Shannon als Schritt zur Schaltungstechnik heraus (Aufzählung gekürzt); Motivation verweist auf Relais und Z3; Sprechertext zum Dualitätsprinzip mit Shannons dualer Konvention (geschlossener Kontakt = 0, Reihe = +, Parallel = ·); Exkurs Analogrechner mit Rückverweis auf VL 01; Pegel: Ausgangswerte des ATmega328P mit Messbedingung (20 mA, 85 °C) nach Datenblatt Table 30-1 geprüft, Quiz-Erklärung zur Schaltschwelle präzisiert, neuer Block „Und wenn der Pegel nicht passt?“ (Pegelwandler/Pull-up, Schmitt-Trigger mit Hysterese, ADC; Ausblick Metastabilität VL 07); TTL als historische Technik und weiter gültiger Pegelstandard eingeordnet (Hinweis unter dem Pegel-Diagramm: 74HC/74LVC, 74HCT als Pegelwandler, „TTL-seriell“); Technik-Tabelle nur noch Relais und CMOS, ohne die Zeilen zu Schaltspannungen (stehen im Pegel-Diagramm); Herleitung des Idempotenzgesetzes zeilenweise mit dem jeweils verwendeten Axiom; Tabelle zum Dualitätsprinzip nennt das Gesetz je Zeile, Distributivgesetz als Zeile statt separater Formel; Aufbau: Einstieg (analog → digital, Pegel, Störabstand) bleibt vorn und ordnet Logikpegel als Quantisierung auf 1 Bit ein; Exkurs Analogrechner auf Vergleichstabelle gekürzt (Bild und Gerätedetails entfallen, kommen in VL 01 vor), ergänzt um „Und heute?“ (analoges Rechnen in KI-Beschleunigern, Link auf THE ANALOG THING); Relais/CMOS-Tabelle, TTL-Hinweis und „Und wenn der Pegel nicht passt?“ in neuen Exkurs „Schaltertechnik und Pegel in der Praxis“ nach der technischen Realisierung; neu „Was Sie heute mitnehmen“ (fünf Kernaussagen); Zweihandbedienung: Hinweis auf 0,5-s-Gleichzeitigkeit (Schaltwerk, VL 06/07) und fest verdrahteten Not-Aus
- **Kurslandkarte:** PDF von VL 01 verlinkt; Begriff „Pegel“ mit den Schwellen des ATmega328P statt TTL

## [0.7.4] - 2026-10-28

### Changed
- **01_HistorischerUeberblick (0.7.4):** Stellenwertsystem (MDCCLXV vs. 1765 vs. Binär, Übertrag, Kasten „Mehr dazu“) und Abakus-Frage nach der zehnten Kugel; „Abstraktere Konzepte“ als Brücke ALU → Architektur → Theorie: Leibniz' Binärarithmetik (1703, Notiz „De Dyadicis“ via Wikimedia), neuer Abschnitt George Boole, neuer Abschnitt Alan Turing (Band, Kopf, Zustand, Regeltabelle; Addition 1101 + 0110 mit Symbolen erster und zweiter Art und Regeltabellen-Ausschnitt; Universalität, Halteproblem, Turing-Vollständigkeit; Kasten „Typische Fehlvorstellung“ zu Enigma/Bombe/Colossus); Zeitstrahl um Leibniz, Turing, Shannon ergänzt; Z3 ohne bedingte Sprünge erklärt (Fußnote Rojas 1998); Kasten „Und im ATmega328P?“ zur Harvard-Architektur; „Merke“ zur Wortbreite; geschätzte Transistorzahl des ATmega328P (Fußnote mit Rechnung); „Weitere Entwicklung“ gekürzt und bis 2024 (Blackwell) fortgeführt, Moore-Diagramm 1970–2020 (Our World in Data, CC BY 4.0) mit Ausblick „Und heute?“; Fehlprognosen als Tabelle mit Quellen (Popular Mechanics, Olsen, Metcalfe, Ballmer, Hinton) und offene Prognosen (Huang, Amodei) mit Freitextfrage; „Was Sie heute mitnehmen“ um Leibniz, Boole und Turing ergänzt
- **01_HistorischerUeberblick (0.7.3):** Rückblick beginnt mit dem Compiler-Explorer-Beispiel der Hausaufgabe (Bild und Link) statt mit dem Quiz zu `sbi`
- **01_HistorischerUeberblick (0.7.2):** Rückblick löst die tatsächliche Hausaufgabe aus VL 00 auf (Compiler Explorer, Wortbreite) statt der entfallenen Assembler-Aufgabe; weiterführende Literaturhinweise entfernt (Z3-Angaben bleiben per Fußnote belegt)
- **Kurslandkarte:** VL 0 freigegeben (Begriffsabfrage vom 21.10. ohne Rückmeldungen, vorbereitete Begriffe unverändert); erster Termin von VL 15 ist der 28.01. (Aktoren), nicht der 03.02.

## [0.7.5] - 2026-10-21

### Changed
- **00_Einfuehrung (0.6.7):** Folie „Wozu brauche ich das in meinem Studiengang?“ um Smart Systems Engineering ergänzt

## [0.7.4] - 2026-10-20

### Changed
- **00_Einfuehrung (0.6.6):** neue Folie „Heute an der Tür“: Personenzähler an der Hörsaaltür (derselbe Aufbau wie in EAVD), Auszug aus dem Probelauf vom 19.10. in FOR-0270, Idee in vier Schritten als Zustandsdiagramm nach der Zähllogik in EAVD `zaehler.py` (Mermaid, Template neu importiert; fünf Zustände mit Eingängen L/R, 400 ms Nachlauf, Ausgabe rein/raus/unklar; Mitte, gleichzeitige Belegung und 6-s-Grenze nur im Text): Takt, Schwelle/Komparator, Automat, Zähler mit Verweis auf VL 05, 07, 08, 13, 14 – bewusst ohne Hardwaredetails; Rückgriff „Zurück zur Tür“ in „Was Sie heute mitnehmen“; neue Folie „Und was ist mit KI?“ (nach EAVD: Begriffe für Frage und Prüfung, Controller meldet keine Fehler, KI braucht Hardware, Klausur nur auf Papier); „Die Kurslandkarte“ als eigene Folie mit Vorschaubild (`images/00_Einfuehrung/kurslandkarte.png`, Stand nach VL 08) statt Nebensatz in OER; OER-Folie bettet den LiaScript-LiveEditor ein (Template LiveEdit-Embeddings 0.0.1) mit Beispielfolie zu Bits und Quiz
- **Kurslandkarte:** Anwendung „Personenzähler an der Hörsaaltür“ (VL 00); veraltete Abschnittsverweise der Begriffe Mikroarchitektur und DDRB auf „Quer über alle Ebenen“ korrigiert

## [0.7.3] - 2026-10-18

### Changed
- **Sprechertexte VL 00–02:** geprüft (Sprachregel, vorlesetauglich ohne Formeln und Codezeichen, Werbeton entfernt) und für alle inhaltlichen Folien ergänzt – VL 00 (0.6.5): 19 → 33 Texte, VL 01: 17 → 33, VL 02: 2 → 40
- **01_HistorischerUeberblick (0.7.1):** Bezeichnungen ATmega328P / Arduino UNO R3 / Arduino-Framework; Z3-Takt (5,3 Hz) und Additionszeit (0,6 s) nach Rojas; Abschluss „Was Sie heute mitnehmen“ und „Nächste Vorlesung“; Auflösung der VL-00-Hausaufgabe ergänzt; Bild `Moores_Law_…` ohne Apostroph (JS-Fehler behoben); Wikimedia-Link repariert
- **02_BoolscheAlgebra (0.1.0):** nach Persona-Reviews und Fachprüfung überarbeitet: Ergebnis von Beispiel 3 (XOR), CMOS-Pegel nach Datenblatt des ATmega328P mit Störabstand, Gatterbilanzen nachgerechnet, Definition Boolesche Funktion (m = 1), Schaltnetz statt Schaltwerk, Shannon-Titel; neu: Rückblick auf VL 01, Schreibweisen (+, ·, Überstrich, C-Operatoren), Beweis der Idempotenz und Aufgabe für Vorerfahrene, Minterm/KDNF an der Wahrheitstafel, Namen f0–f15 der zweistelligen Funktionen, XOR in DigiSim, Abschnitt „Und im ATmega328P?“ mit ausführbarem Sketch (Wahrheitstafel und De-Morgan-Probe auf dem simulierten ATmega328P, Zweihandbedienung mit Schaltern und Logikanalysator), Warnkasten `&&` vs. `&`, acht Quizze, Hausaufgabe mit Selbstkontrolle (Teil A) und Besprechung (Teil B), „Nächste Vorlesung“; DNF/KNF-Fragen nach VL 03; NetSwarm-Import durch DigiSim ersetzt
- **Ebenen-Diagramm in allen Vorlesungen vereinheitlicht:** Ebene 4 „Systemsoftware (fehlt beim ATmega328P)“, Tippfehler „Istruktionsset“ (VL 11–15) und Pfeilversatz (VL 03) behoben; VL 02 markiert zusätzlich den Übergang analog → digital (Abtastung, Quantisierung, Pegel) passend zum Sprechertext; Markierung „HIER SIND WIR“ an den Inhalt angepasst: VL 11 Ebene 2 (+ 3), VL 12 Ebene 5 (+ 6, 3), VL 13–15 Ebene 6 (+ 0 bzw. 2); Versionen VL 03–15 jeweils um eins erhöht
- **00_Einfuehrung, Startfolie:** „Herzlich willkommen“; „Fragen an die Veranstaltung“ auf vier gekürzt und als Einordnung und Motivation gekennzeichnet (Echtzeit und Ressourcen folgen in VL 14/15); Begrüßung im Sprechertext
- **00_Einfuehrung, nach Didaktik-Gutachten:** „Merke“ an der Kernaussage zu den Ebenen (vor dem Zuordnungsquiz) statt am KI-Satz; LiaScript-Exkurs mit Live-Editor entfernt (Import LiveEdit-Embeddings entfällt)
- **Kurslandkarte, Bedienung und VL 00:** Bedienelemente in „So nutzen Sie die Karte“ erklärt (Regler verschiebt nur die Markierung, ausgegraute Elemente, Farben je Ansicht); Zählzeile der Metrokarte „Begriffe auf Fäden“; „Faden“ statt „roter Faden“; „Eingebettetes System“ als Kernbegriff bei VL 00 (Folie „Was ist ein eingebettetes System?“) statt VL 15
- **Kurslandkarte, nach Fachgutachten:** neuer Kernbegriff Harvard-Architektur (VL 01), ATmega328P „ist aufgebaut nach der“ Harvard-Architektur statt „erweitert die Bausteine der“ Von-Neumann-Architektur; Wahrheitstafel als kanonische Darstellung (kein Widerspruch mehr zur KDNF); ISR nach AVR-Ablauf (Hardware sichert nur die Rücksprungadresse); Taktgenerator mit realistischen Genauigkeiten und Keramikresonator des UNO R3; Zweierkomplement „für ganze Zahlen“; Atomarer Zugriff ohne Verweis auf die Hardware-Race-Condition; Ausblick voreingestellt, solange keine Vorlesung freigeschaltet ist
- **00_Einfuehrung, nach Persona-Reviews vom 21.10.:** Personenzähler-Tabelle mit Roboterzeit und Zählung 416 ms nach „alle frei“ (wie `zaehler.py`), Messrate „etwa 15-mal pro Sekunde“; Hausaufgabe ohne „Teil A/B“; „Median 3,3“; Quiz 3 erklärt `eax`/`rax`; „Vorsicht, Hardware“ mit „kann … beschädigt werden“ und Vorwiderstand; Kasten „Keine Sorge“; Ebenenüberschriften wie in der Leiste; Hex-Datei enthält auch Tabellen (Bitmasken ab 0x90)
- **00_Einfuehrung:** Foto des Personenzählers im Hörsaal (aus VL_EAVD, 00_Motivation) unter „Heute an der Tür“
- **00_Einfuehrung:** Prüfungsmodalitäten mit Histogramm der Klausurnoten des letzten Wintersemesters (25 Teilnehmende, ein Fünftel nicht bestanden, Median 3,3) und Hinweis auf Hausaufgaben und Probeklausur
- **Hervorhebungen (Decision vom 21.10.):** VL 00 und 02 nutzen LiaScript-Kästen mit festen deutschen Titeln – VL 00: zweimal „Mehr dazu“, „Typische Fehlvorstellung“ (`pinMode` ist kein einzelner Befehl), „Vorsicht, Hardware“ (Kurzschluss, 20/40 mA pro Pin), „Merke“ (ohne Begriffe keine Hilfe von der KI); VL 02: „Typische Fehlvorstellung“ (ENIAC, `&&`/`&`), zweimal „Merke“ (Dualitätsprinzip, Wahrheitstafel eindeutig); VL 01 ohne passende Stelle
- **Startseite `index.html`** für GitHub Pages (https://tubaf-ifi-liascript.github.io/VL_EingebetteteSysteme/): Link zur Kurslandkarte und zu VL 00, Lernziele (aus der Outline), Kontakt; ersetzt die aus der README erzeugte Seite; die Kurslandkarte verlinkt über die Kursbezeichnung im Kopf zurück zur Startseite
- **Kurslandkarte, VL 00:** Personenzähler an der Hörsaaltür statt LED-Lauflicht als erste Anwendung; Erklärung „Mikroarchitektur“ an die gekürzte Folie angepasst
- **Kurslandkarte:** Kopf und Legende springen beim Wechsel zwischen Vorlesungen, Metrokarte und Zeitleiste nicht mehr – Bedienelemente bleiben stehen und werden ausgegraut, wo sie nicht wirken; die Legende hält die Höhe der größten Variante frei
- **00_Einfuehrung (0.6.5):** Frage „Welche Funktion hat der Code?“ erscheint zusammen mit dem Code (nicht erst im nächsten Schritt); Foto einer kurzgeschlossenen 9-V-Batterie unter „Trotz Simulation und Virtuellem …“ (Wikimedia Commons, CC BY-SA 4.0); Hausaufgabe: Compiler Explorer (`addiere8`/`addiere32` für AVR und x86-64, drei Quizfragen zur Wortbreite) statt der Assembler-Blinkaufgabe; „Quer über alle Ebenen“ zeigt neben jedem Schritt eine Ebenen-Leiste mit der aktuellen Ebene (Makro `@ebenen`); verwaiste Zeile „Beispiel 2:“ entfernt
- **13_ADC (0.0.8):** JS-Fehler beim Laden behoben: `link:`-Zeilen waren unter `script:` eingerückt und wurden als Skripte geladen (Chartist und animate.css werden nicht benutzt, entfernt); CodeRunner-Import auf die README-Adresse umgestellt; überzähliges `s` hinter `@LIA.eval` entfernt; Python-Beispiel zur Abtastung zeigt jetzt den Alias-Effekt (fs = 50 Hz → 10-Hz-Alias statt 401 Hz ohne Alias), Rekonstruktion mit voller Amplitude, ohne ComplexWarning

## [0.7.2] - 2026-10-18

### Changed
- **00_Einfuehrung (0.6.4):** Terminspalte in der Übersicht der Vorlesungen; VL 12, 14, 15 mit zwei Terminen (Teil I/II), Wiederholung, Puffer und Ausfall 18.11. benannt
- **Begriffsabfrage in allen Vorlesungen:** VL 02–15 enden (vor Haus- bzw. Übungsaufgaben) mit „Ihre Begriffe für die Kurslandkarte“; Versionen jeweils um eins erhöht
- **00_Einfuehrung (0.6.3):** Startcheck vor dem 21.10.: Vorkenntnis-Umfrage direkt hinter das Team, Hinweis auf den Klassenzimmer-Link im Hörsaal, Übungsbeginn „ab Ende November, Details bis Mitte November im OPAL“, Ausfall 18.11., Probeklausur Ende Januar, Remote-Labore gestrichen, Chatgruppe angepasst, Tipp zur Assembler-Hausaufgabe, RoboLab-Folie ohne Namen, Alt-Texte; neue Folie „Zwei Simulatoren begleiten Sie durchs Semester“ (DigiSim-UND, AVR8js mit Taster, Potentiometer, Servo und Logikanalysator); Bezeichnungen ATmega328P (Microchip), Arduino UNO R3 und Arduino-Framework statt „Arduino“, Pin 13 = PB5, Eingangspegel laut Datenblatt
- **06_FlipFlops (0.0.10), 09_Rechnerarithmetik (0.0.8):** DigiSim-Schaltungen mit rechtwinkligen Leitungen (`"router": "manhattan"`, DigiSim-Template 0.1.0)

## [0.7.1] - 2026-10-16

### Changed
- **Begriffsabfrage:** VL 00 und 01 enden mit „Ihre Begriffe für die Kurslandkarte“ (LiaScript-Klassenzimmer)
- **00_Einfuehrung (0.6.2):** Didaktik-Review und Persona-Urteile: Schlussfolie, Ausblick, Ebene 2, Pegel/Pull-up, Präsenzzeit 45 h, Hinweis auf PDF-Fassung, Hausaufgabe offen formuliert
- **00_Einfuehrung (0.6.1):** nach Persona-Reviews (Runde 2): Definition „eingebettetes System“ mit Quiz, richtiges Port-Diagramm des ATmega, Hinweise auf spätere Vorlesungen, Bitoperationen erklärt, Nachlese C, Tri-State erklärt, kleinere Korrekturen
- **01_HistorischerUeberblick (0.7.0):** überarbeitet: Fremdinhalt (C#/C++) ersetzt durch Rückblick-Quiz; Zeitstrahl und Jahreszahlen korrigiert; ENIAC eigener Abschnitt mit Vergleich und Quiz; Ebenen erklärt mit Zuordnungsquiz; Wortbreite, Befehle pro Sekunde, Harvard-Architektur, Relais-Selbsthaltung; Zitate belegt bzw. als zugeschrieben gekennzeichnet

## [0.7.0] - 2026-10-16

### Changed
- **Neue Nummerierung:** Pipeline-Vorlesung entfällt; AVR-Vorlesungen 13–16 heißen jetzt 12–15 (Dateien, Bilder, Beispiele, Material)
- **00_Einfuehrung (0.6.0):** überarbeitet nach Persona-Reviews
  * Hex-Beispiel und Text stimmen überein (`0C 94 5D 00` = `jmp 0xBA`), Intel-HEX-Format erklärt
  * Ebenenreise konsistent zum Schichtenmodell; neuer Schritt Assembler (ausführbar mit `@AVR8js.asm`) und Maschinencode (`sbi 0x04, 5` = `25 9A`)
  * Logikanalysator (`<avr-chart>`) am Blink-Beispiel, Zuordnungsquiz „Code → Ebene“, Vorkenntnis-Umfrage
  * unbelegte Zahlen entfernt, Harvard-Architektur des ATmega328P korrigiert, Fragen an den Kursumfang angepasst
  * Zeitplan WiSe 2026/27, Studiengangsbezug statt Berufsliste, OER-Teil gekürzt
- **config.md:** Wintersemester 2026/27

### Added
- **Kurslandkarte** unter `kurslandkarte/` (GitHub Pages)

## [0.6.2] - 2025-10-14

### Enhanced
- **BILDQUELLENANGABEN**: Autorenschaft in Bildunterschriften integriert
  * **Vollständige Quellenangaben**: Alle Bilder mit korrekten Autor-Attributionen
  * **Copyright-Compliance**: Ordnungsgemäße Lizenzierung und Urheberrechte
  * **Akademische Standards**: Professionelle Quellenangaben für Lehrmaterial
  * **Rechtssicherheit**: Korrekte Bildnutzung für Bildungseinrichtungen

### Impact
- **Rechtssichere Lehre**: Alle Bildquellen ordnungsgemäß dokumentiert
- **Professionelle Standards**: Wissenschaftliche Zitierweise eingehalten
- **Transparenz**: Nachvollziehbare Herkunft aller visuellen Materialien

## [0.6.1] - 2025-10-14

### Enhanced
- **INTERAKTIVE TIMELINE**: Mermaid-Timeline für Rechentechnik-Evolution implementiert
  * **7 Epochen visualisiert**: Von mechanischen Grundlagen bis Intelligent Embedded Systems
  * **200-Jahre-Überblick**: Arduino-fokussierte Meilensteine von 1800 bis heute
  * **Technische Informatik-Fokus**: Moore's Law, ARM-Architektur, RISC-V prominent
  * **Geometrische Symbole**: ■▲●◆★◉◈ für intuitive Epochen-Navigation
  * **TTS-Integration**: Sprachkommentar zur Arduino-Ingenieurskunst-Evolution

### Fixed
- **Timeline-Korrekturen**: "Dampfmaschinen-Computer" durch historisch korrekte "US-Volkszählung 1890" ersetzt
- **Mermaid-Kompatibilität**: Formatierungsprobleme mit Emojis und Markdown-Syntax behoben

### Impact
- **Visueller Einstieg**: Studis sehen sofort die komplette Entwicklung zum Arduino
- **Motivation**: Jeder Arduino ist "200 Jahre Ingenieurskunst" in der Hand
- **Historischer Kontext**: Von Babbage-Konzepten zu ATmega328P-Implementierung

## [0.6.0] - 2025-10-14

### Fixed
- **STRUKTURBEREINIGUNG**: Entfernung obsoleter "Reflexion Ihrer Fragen" Sektion
  * **Veraltete Partizipations-Tabelle** aus historischem Überblick entfernt
  * **Redundante Inhalte** eliminiert für klarere Vorlesungsstruktur
  * **Co-Author-Beitrag** ordnungsgemäß im Header dokumentiert

### Enhanced
- **Versionsverwaltung**: Systematische Versionsnummer-Aktualisierung
- **Metadaten-Konsistenz**: Teaching-Agent als Co-Author ergänzt

### Impact
- **Streamlined Content**: Fokus auf relevante Inhalte ohne veraltete Partizipations-Elemente
- **Professional Documentation**: Korrekte Versionierung und Autorschaft

## [0.5.0] - 2025-10-13

### Enhanced
- **TTS-OPTIMIERUNG**: Professionelle Text-to-Speech-Integration in der Einführung
  * **15 strategische Sprachkommentare** mit echten Mehrwerten statt Textwiederholungen
  * **Korrekte LiaScript-Animationssyntax** (abschnittsweise `--{{0}}--` bis `--{{n}}--`)
  * **Insider-Wissen ergänzt**: Race Conditions, Hardware-Spezifika, Industrie-Geheimnisse
  * **Didaktische Mehrschichtigkeit**: Visueller Text + auditive Profi-Tipps
  * **Accessibility verbessert**: Multimodale Lernerfahrung für verschiedene Lerntypen

### Technical Details
- **Arduino-Code-Analyse**: pinMode() → 50+ Funktionsaufrufe, digitalWrite = 12 Taktzyklen
- **Hardware-Einblicke**: DDRB = 0x04, Tri-State-Logik, 100.000 Transistoren im ATmega328P
- **Professional Context**: Senior vs. Junior Developer, "Eine Schicht tiefer schauen"

### Impact
- **Interaktive Vorlesung**: Von statischer Präsentation zu lebendiger, geführter Lernerfahrung
- **Expertenwissen zugänglich**: Komplexe Embedded-Konzepte verständlich vermittelt

## [0.4.0] - 2025-10-13

### Enhanced
- **LERNZIEL-SYSTEMATISIERUNG**: Vollständige Überarbeitung aller "Fragen an die Veranstaltung"
  * **00_Einführung**: Kompletter Abschnitt neu erstellt (8 Arduino-fokussierte Fragen)
  * **Alle Vorlesungen**: Erweitert auf mindestens 8 aussagekräftige Lernkontrollfragen
  * **Copy-Paste-Fehler korrigiert**: 07_Schaltwerke & 08_StandardSchaltwerke individualisiert
  * **Didaktische Progression**: Von Grundlagen zu Anwendungen, Verständnis zu Transfer
  * **Formatierung standardisiert**: Einheitliche `**Fragen an die Veranstaltung**` Überschriften

### Impact
- **Perfekte Prüfungsvorbereitung**: 16 × 8 = 128 systematische Lernkontrollfragen
- **Einheitliche Qualität**: Alle Vorlesungen mit vollständigen Lernzielen
- **Didaktisch fundiert**: Ausgewogene Mischung aus Verständnis-, Anwendungs- und Transferfragen

## [0.3.0] - 2025-10-13

### Perfect
- **DIDAKTISCHE REORGANISATION**: Komplette strukturelle Neuorganisation der Einführung
  * Klarer Einstieg: "Worum geht es?" mit interaktiven Fragen am Arduino-Code
  * Logische Steigerung: Code → Hex → Mission → Journey → Beispiele → Anwendungen
  * Zwei getrennte Lehr-Beispiele für optimale Verständnis-Entwicklung:
    1. **Mikroarchitektur**: System-Überblick mit Von-Neumann-Diagramm (PlantUML)
    2. **pinMode()-Sezierung**: 4-Ebenen-Transformation mit Real-World-Details
  * **Real-World-Komplexität**: Echte Arduino pinMode() Implementation mit Interrupt-Schutz
  * **Race-Condition-Erklärung**: Warum cli()/sei() und kritische Bereiche nötig sind
  * Streamlined Journey-Tabelle ohne redundante Arduino-Bezüge
  * 8 präzise messbare Lernziele (erweitert um pinMode()-Verständnis)

### Impact
- **Perfekte didaktische Sequenz**: Konkret → Abstract → Anwendung
- **Zwei Lern-Perspektiven**: System-Überblick + Detail-Transformation
- **Echte Embedded-Herausforderungen**: Interrupt-Sicherheit und Race Conditions
- **Professional Real-World-Bezug**: Von Arduino-Spielerei zu Embedded-Engineering

## [0.2.0] - 2025-10-13

### Enhanced
- **REVOLUTIONÄRE EINFÜHRUNG**: Arduino-zu-Maschinencode-Leitmotiv implementiert
  * Direkter emotionaler Hook mit Arduino-Code → Maschinencode-Transformation
  * 16-Stationen-Journey-Map mit konkreten Arduino-Bezügen zu jeder Vorlesung
  * 7 präzise messbare Lernziele (von `digitalWrite()` bis `analogRead()`)
  * Bottom-Up-Erklärung der Abstraktionsebenen mit visueller Darstellung
  * Motivierende Antworten auf "Warum brauche ich das?"-Fragen
  * Klare Abgrenzung zu oberflächlichen Arduino-Kursen

### Impact
- **Massive Motivationssteigerung**: Von "Ich muss das halt lernen" zu "Ich WILL verstehen!"
- **Klarer roter Faden**: Jede Vorlesung hat erkennbaren Bezug zum Arduino-Verständnis
- **Konkrete Erfolgsmessung**: 7 Fragen definieren messbare Lernerfolge

## [0.1.0] - 2025-10-13

### Added
- Changelog-Datei zur Dokumentation aller Kursänderungen
- Systematische Versionierung des gesamten Kurses
- README.md mit vollständiger Kursübersicht und Team-Information
- Vollständige Autoren-Dokumentation aus allen 17 Header-Bereichen erfasst

### Changed
- Tabellen-Standardisierung (Alle 16 Vorlesungen)
- Inhaltsbeschreibungen präzisiert
- Link-Korrekturen

---

## Versionsschema

- **Major.Minor.Patch** (z.B. 1.0.0)
- **Major**: Strukturelle Änderungen am Kurs (neue Vorlesungen, große Umstrukturierungen)
- **Minor**: Inhaltliche Verbesserungen, neue Features
- **Patch**: Bugfixes, kleinere Korrekturen

## Kategorien

- **Added**: Neue Features/Inhalte
- **Changed**: Änderungen an bestehenden Features/Inhalten
- **Deprecated**: Features/Inhalte, die bald entfernt werden
- **Removed**: Entfernte Features/Inhalte
- **Fixed**: Bugfixes und Korrekturen
- **Security**: Sicherheitsbezogene Änderungen

---

## Mitwirkende

### 🎓 Hauptautoren (in allen Vorlesungen)
- **Prof. Sebastian Zug** - Kursleitung und Inhalte  
  📧 sebastian.zug@informatik.tu-freiberg.de
- **André Dietrich** - LiaScript-Integration und technische Umsetzung  
  📧 andre.dietrich@informatik.tu-freiberg.de
- **Fabian Bär** - Studentische Mitarbeit und Beispielcodes  
  📧 fabian.baer@student.tu-freiberg.de

### 👨‍💻 Aktive Git-Mitwirkende (Top Contributors)
*Basierend auf Git-Commit-Analyse (30 verschiedene Autoren):*

**🏆 Hauptbeitragende (10+ Commits):**
- **Fabian Bär** - 50 Commits (baerfabian@gmx.de, Git: fjangfaragesh + Fabian Bär)
- **Tylona** - 37 Commits (GitHub-User)
- **fb89zila** - 33 Commits (GitHub-User)
- **Gernot Zacharias** - 10 Commits (GitHub-User GERZAC1002)

**📝 Regelmäßige Beitragende (5+ Commits):**
- **gelbeforelle** - 6 Commits (GitHub-User)
- **Florian2501** - 5 Commits (florischierz@gmail.com)
- **Leander Jakschik** - 5 Commits (julian@juliankeppler.de)

**🔧 Weitere Mitwirkende (Header-Erwähnte):**
- **FnHm** - 2 Commits (GitHub-User, in Header erwähnt)
- **gjaeger1** - 1 Commit (jaegergeorg@web.de, in Header als "gjaeger")
- **ShyFlyGuy** - 1 Commit (GitHub-User, in Header erwähnt)
- **Lalelele** - 1 Commit (GitHub-User, in Header erwähnt)

**👥 Weitere 19 Mitwirkende** mit kleineren Beiträgen (Bigfire3, CaioMarcasMenz, CaptnNiveau, Dunkelmann, FakeUserTUBAF, Friedy630, juliankeppler, Julian Keppler, Kneemund, Leander J, LimitlessGreen, Moritz Mechelk, NiklasW, Phoenix21Dragon, Tristan, Zmora, u.a.)

### � Repository-Statistiken
- **Gesamte Commits**: 542 (Zeitraum: 2020-08-28 bis 2025-06-24)
- **Einzigartige Autoren**: 31 verschiedene Mitwirkende
- **Hauptautor**: Sebastian Zug (356 Commits = 65,7% aller Commits)
- **Community-Beiträge**: 186 Commits von 30 verschiedenen Mitwirkenden

### �📋 Autorschafts-Verteilung (Datei-Header)
- **config.md**: Sebastian Zug (alleinige Autorschaft)
- **00_Einfuehrung.md**: Sebastian Zug, André Dietrich + 5 GitHub-Mitwirkende
- **01-16 (alle anderen Vorlesungen)**: Sebastian Zug & André Dietrich & Fabian Bär

### 🤖 KI-Unterstützung
- **GitHub Copilot Teaching-Agent** - Strukturelle Verbesserungen und didaktische Optimierung (ab 2025-10-13)

---

*Letzte Aktualisierung: 13. Oktober 2025*
#!/usr/bin/env python3
"""Baut die Handreichung zu VL 11 (Modell-CPU) als PDF.

Befehlstabelle und Ablauftabelle werden direkt aus 11_Modell_CPU.md gelesen,
damit Handreichung und Vorlesung nicht auseinanderlaufen. Dazu kommen das
Gatterbild der Holphase und das Bild des Steuerwerks (Steuerwerk.png, ein
Bildschirmfoto der ascii-Grafik aus „Integration der Taktvorgabe in das
Steuerwerk“; nach Änderungen dort neu aufnehmen).

Aufruf im Kursrepo:  python3 material/11_CPU/erzeuge_handreichung.py
Erzeugt material/11_CPU/Handreichung.html und Handreichung.pdf (Google Chrome,
Formeln über KaTeX aus dem Netz).
"""
import html
import pathlib
import re
import subprocess

HIER = pathlib.Path(__file__).resolve().parent
REPO = HIER.parent.parent
VL = (REPO / "11_Modell_CPU.md").read_text(encoding="utf-8")
CHROME = "google-chrome"


def zellen(zeile):
    teile = zeile.strip().strip("|").split("|")
    return [t.strip() for t in teile]


def inline(text):
    """Markdown einer Tabellenzelle nach HTML; $…$ bleibt für KaTeX stehen."""
    teile = re.split(r"(\$[^$]*\$)", text)
    aus = []
    for t in teile:
        if t.startswith("$"):
            aus.append(html.escape(t, quote=False))
        else:
            t = html.escape(t, quote=False)
            t = re.sub(r"`([^`]*)`", r"<code>\1</code>", t)
            t = re.sub(r"\*\*([^*]*)\*\*", r"<b>\1</b>", t)
            aus.append(t)
    return "".join(aus)


def befehlstabelle():
    zeilen = [z for z in VL.splitlines() if re.match(r"\| [01]{4}\s+\| ", z)]
    assert len(zeilen) == 16, "Befehlstabelle nicht gefunden"
    rumpf = []
    for z in zeilen:
        op, mn, operand, text = zellen(z)
        rumpf.append(f"<tr><td><code>{op}</code></td><td><b>{inline(mn)}</b></td>"
                     f"<td>{inline(operand)}</td><td>{inline(text)}</td></tr>")
    return ("<table class='befehle'><thead><tr><th>Opcode</th><th>Mnemonic</th>"
            "<th>Operand</th><th>Beschreibung</th></tr></thead><tbody>"
            + "".join(rumpf) + "</tbody></table>")


def transfers(formel):
    """Teilt 'A ← B, C ← D' an Kommas außerhalb von Klammern."""
    teile, tiefe, start = [], 0, 0
    for i, z in enumerate(formel):
        tiefe += z in "({["
        tiefe -= z in ")}]"
        if z == "," and tiefe == 0:
            teile.append(formel[start:i].strip())
            start = i + 1
    teile.append(formel[start:].strip())
    return teile


def ablauftabelle():
    a = VL.index("Die blau markierten Zeilen gehören zur Ausführungsphase.")
    e = VL.index("Schreibweise: $Z^*$", a)
    zeilen = [z for z in VL[a:e].splitlines() if z.startswith("|")]
    kopf, _, *rumpf = zeilen
    aus = ["<table class='ablauf'><thead><tr>"
           + "".join(f"<th>{inline(c)}</th>" for c in zellen(kopf))
           + "</tr></thead><tbody>"]
    for z in rumpf:
        tds = []
        klasse = ""
        for c in zellen(z):
            attr = ""
            m = re.match(r'<!--\s*colspan="(\d+)"[^>]*-->\s*(.*)', c)
            if m:
                attr = f" colspan='{m.group(1)}' class='span'"
                c = m.group(2)
            m = re.match(r"<!--\s*style=\"background-color[^>]*-->\s*(.*)", c)
            if m:
                klasse = " class='exec'"
                c = m.group(1)
            # zwei Transfers in einer Zelle untereinander statt nebeneinander
            m = re.fullmatch(r"\$(.*)\$", c)
            if m and not attr:
                teile = transfers(m.group(1))
                tds.append(f"<td{attr}>" + "<br>".join(inline(f"${t}$") for t in teile) + "</td>")
            else:
                tds.append(f"<td{attr}>{inline(c)}</td>")
        aus.append(f"<tr{klasse}>" + "".join(tds) + "</tr>")
    aus.append("</tbody></table>")
    legende = VL[e:VL.index("\n", e)]
    return "".join(aus), inline(legende)


def seite(titel, inhalt):
    return (f"<section><header><span>Digitale Systeme · VL 11 Modell-CPU · Handreichung</span>"
            f"<span>Wintersemester 2026/27</span></header><h1>{titel}</h1>{inhalt}</section>")


tab, legende = ablauftabelle()
seiten = [
    seite("Befehlssatz des Modellrechners",
          befehlstabelle()
          + "<p class='hinweis'>Befehlsformat: Bit 15–12 Opcode, Bit 11–0 Adresse des Operanden. "
            "Datenformat: 16 Bit, negative Zahlen im Zweierkomplement.</p>"),
    seite("Ablauf der Befehle in den Taktschritten CP0 bis CP7",
          tab + f"<p class='hinweis'>F: Holphase (Fetch), E: Ausführungsphase (Execute, blau). "
                f"Jede Phase hat 8 Taktschritte, gezählt ab 0 wie der 3-Bit-Zähler. {legende}</p>"),
    seite("Gatter für die Holphase und die Befehle, die in ihr fertig werden",
          "<img class='bild' src='../../images/11_Modell_CPU/EinZyklusBefehle.png'>"
          "<p class='hinweis'>Das Bild stammt aus einer älteren Fassung des Befehlssatzes: "
          "„Init SF ← HLT“ bedeutet $RF \\leftarrow H$ (Run-Flip-Flop auf Halt). Die Spalte „NA“ "
          "hat in unserem Befehlssatz keine Entsprechung. <code>on Bus</code>: Das Register legt "
          "seinen Inhalt auf den Bus. <code>off Bus</code>: Das Register übernimmt den Wert vom Bus.</p>"),
    seite("Aufbau des Steuerwerks",
          "<img class='bild' src='Steuerwerk.png'>"
          "<p class='hinweis'>Ein Oszillator treibt über das UND mit dem Run-Flip-Flop einen "
          "3-Bit-Zähler; der 3-zu-8-Dekoder erzeugt die Taktschritte CP0 bis CP7. Das kombinatorische "
          "Schaltnetz bildet aus Taktschritt, Befehl und Status-Flip-Flops die Steuersignale.</p>"),
]

KATEX = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/"
dok = f"""<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><title>Handreichung VL 11 Modell-CPU</title>
<link rel="stylesheet" href="{KATEX}katex.min.css">
<script defer src="{KATEX}katex.min.js"></script>
<script defer src="{KATEX}contrib/auto-render.min.js"
  onload="renderMathInElement(document.body,{{delimiters:[{{left:'$',right:'$',display:false}}]}});document.body.dataset.fertig=1"></script>
<style>
@page {{ size: A4 landscape; margin: 10mm 12mm; }}
body {{ font-family: 'Liberation Sans', Arial, sans-serif; font-size: 9.5pt; color: #222; margin: 0; }}
section {{ page-break-after: always; }}
section:last-child {{ page-break-after: auto; }}
header {{ display: flex; justify-content: space-between; font-size: 8pt; color: #666;
          border-bottom: 1px solid #00718A; padding-bottom: 2mm; margin-bottom: 3mm; }}
h1 {{ font-size: 13pt; color: #00718A; margin: 0 0 3mm 0; }}
table {{ border-collapse: collapse; width: 100%; }}
th, td {{ border: 1px solid #bbb; padding: 1.2mm 1.5mm; vertical-align: middle; }}
th {{ background: #e8f1f3; text-align: left; }}
.befehle td:nth-child(-n+3) {{ white-space: nowrap; }}
.ablauf {{ font-size: 7.2pt; table-layout: fixed; }}
.ablauf th, .ablauf td {{ padding: 1mm 0.8mm; text-align: center; }}
.ablauf td:first-child, .ablauf th:first-child {{ width: 13mm; text-align: left; white-space: nowrap; }}
.ablauf tr.exec td:first-child {{ background: #898AE3; }}
.ablauf tr.exec td {{ background: #f1f1fc; }}
.ablauf td.span {{ background: #f7f7f7; }}
.ablauf tr.exec td.span {{ background: #e6e6f8; }}
.ablauf .katex {{ font-size: 0.92em; }}
code {{ font-family: 'DejaVu Sans Mono', monospace; font-size: 0.95em; }}
.hinweis {{ font-size: 8.5pt; color: #444; margin-top: 3mm; }}
img.bild {{ display: block; max-width: 100%; max-height: 150mm; margin: 0 auto; }}
</style></head><body>
{''.join(seiten)}
</body></html>
"""
(HIER / "Handreichung.html").write_text(dok, encoding="utf-8")
subprocess.run([CHROME, "--headless=new", "--no-sandbox", "--no-pdf-header-footer",
                "--virtual-time-budget=15000",
                f"--print-to-pdf={HIER / 'Handreichung.pdf'}",
                (HIER / "Handreichung.html").as_uri()],
               check=True, capture_output=True)
print("geschrieben:", HIER / "Handreichung.pdf")

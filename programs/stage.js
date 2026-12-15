// Gemeinsame Hilfen für die Simulatoren des Modellrechners.
//
// fitStage(): Die Oberflächen sind absolut positioniert und für eine feste
// Größe gezeichnet. Alles liegt in <div id="stage" style="width:…; height:…">;
// dieses Element wird auf die Größe des iframes skaliert. Als eigene Seite
// wird es nur verkleinert (höchstens 100 %) und zentriert.
//
// simParams(): Parameter aus der URL, sowohl ?name=wert als auch #name=wert
// (der Teil nach # funktioniert auch auf Servern, die keine Query-Strings
// an statische Dateien erlauben). Werte nach # haben Vorrang.

function fitStage() {
    const stage = document.getElementById("stage");
    if (!stage) return;
    let s = Math.min(window.innerWidth / stage.offsetWidth,
                     window.innerHeight / stage.offsetHeight);
    // Als eigene Seite geöffnet: nur verkleinern, nie vergrößern, und
    // waagerecht zentrieren. Im iframe der Vorlesung füllt die Oberfläche
    // den Rahmen aus.
    if (window.self === window.top) {
        s = Math.min(s, 1);
        stage.style.marginLeft =
            Math.max(0, (window.innerWidth - stage.offsetWidth * s) / 2) + "px";
    } else {
        stage.style.marginLeft = "0px";
    }
    stage.style.transform = "scale(" + s + ")";
}
window.addEventListener("resize", fitStage);
window.addEventListener("load", fitStage);

function simParams() {
    const params = new URLSearchParams(window.location.search);
    new URLSearchParams(window.location.hash.replace(/^#/, ""))
        .forEach((value, key) => params.set(key, value));
    return params;
}

// labelSignals(): schreibt neben die Kästchen der Steuersignale ihren Namen
// (wie in computer/controlsignals.js) und als Tooltip den Transfer.
const SIGNAL_LABELS = {
    mbrInputEnable:  ["mbrIn",   "MBR ← Bus"],
    mbrOutputEnable: ["mbrOut",  "Bus ← MBR"],
    marInputEnable:  ["marIn",   "MAR ← Bus"],
    memWrEnable:     ["memWrite","M[MAR] ← MBR"],
    memToMbr:        ["memRead", "MBR ← M[MAR]"],
    aIn:             ["aIn",     "A ← Bus"],
    aOut:            ["aOut",    "Bus ← A"],
    aToZ:            ["aToZ",    "Z ← A"],
    oToA:            ["oToA",    "A ← ALU-Ergebnis"],
    irIn:            ["irIn",    "IR ← Bus"],
    irOut:           ["irOut",   "Bus ← IR (Adressteil)"],
    pcIn:            ["pcIn",    "PC ← Bus"],
    pcOut:           ["pcOut",   "Bus ← PC"],
    pcCount:         ["pcInc",   "PC ← PC + 1"],
    swrOut:          ["swrOut",  "Bus ← SWR"],
    outIn:           ["outIn",   "OUT ← Bus"]
};
function labelSignals() {
    for (const id in SIGNAL_LABELS) {
        const el = document.getElementById(id);
        if (!el) continue;
        const [name, transfer] = SIGNAL_LABELS[id];
        el.title = name + ": " + transfer;
        const s = document.createElement("span");
        s.textContent = name;
        s.style.cssText = "font: 10px sans-serif; background: rgba(255,255,255,0.8); padding: 0 2px; margin-left: 2px; vertical-align: middle;";
        if (id === "memWrEnable") {
            // links neben das Kästchen, sonst überdeckt es memRead
            s.style.position = "absolute";
            s.style.right = "100%";
            s.style.top = "2px";
        }
        el.appendChild(s);
    }
}

// addControls(): Knöpfe „Neustart“ (lädt die Seite mit dem Programm aus der
// URL neu) und „Takt“ (ein ganzer Taktimpuls: Haken bei „clock“ setzen und
// nach kurzer Zeit wieder entfernen). left/top in Pixeln der Bühne.
function addControls(left, top) {
    const stage = document.getElementById("stage");
    const clk = document.querySelector("#clk input");
    if (!stage || !clk) return;
    const box = document.createElement("span");
    box.className = "fliege";
    box.style.cssText = "left:" + left + "px; top:" + top + "px; display:flex; gap:6px;";
    const knopf = (text, titel, aktion) => {
        const b = document.createElement("button");
        b.textContent = text;
        b.title = titel;
        b.style.cssText = "font: 14px sans-serif; padding: 2px 10px; cursor: pointer;";
        b.onclick = aktion;
        box.appendChild(b);
        return b;
    };
    const takt = knopf("Takt ▶", "Ein Takt: clock kurz setzen und wieder entfernen", () => {
        if (clk.checked) clk.click();            // falls der Haken noch steht
        clk.click();
        takt.disabled = true;
        const dt = (document.getElementById("deltaTime") || {value: 100}).value * 1;
        setTimeout(() => { if (clk.checked) clk.click(); takt.disabled = false; },
                   Math.max(250, 3 * dt));
    });
    knopf("↺ Neustart", "Simulator mit dem Programm aus dem Link neu starten",
          () => window.location.reload());
    stage.appendChild(box);
}

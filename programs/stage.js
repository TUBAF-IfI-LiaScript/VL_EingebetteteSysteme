// Gemeinsame Hilfen für die Simulatoren des Modellrechners.
//
// fitStage(): Die Oberflächen sind absolut positioniert und für eine feste
// Größe gezeichnet. Alles liegt in <div id="stage" style="width:…; height:…">;
// dieses Element wird auf die Fenstergröße (bzw. die Größe des iframes)
// skaliert.
//
// simParams(): Parameter aus der URL, sowohl ?name=wert als auch #name=wert
// (der Teil nach # funktioniert auch auf Servern, die keine Query-Strings
// an statische Dateien erlauben). Werte nach # haben Vorrang.

function fitStage() {
    const stage = document.getElementById("stage");
    if (!stage) return;
    const s = Math.min(window.innerWidth / stage.offsetWidth,
                       window.innerHeight / stage.offsetHeight);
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

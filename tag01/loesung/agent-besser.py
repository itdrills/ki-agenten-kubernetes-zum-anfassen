import json
import os
import sys
import urllib.request

MODELL_URL = os.environ.get("MODELL_URL", "http://modell.buero:11434/api/chat")
MODELL = os.environ.get("MODELL", "qwen3:1.7b")
RUNDEN = int(os.environ.get("AGENT_MAX_RUNDEN", "5"))
AUFTRAG = "You are a warehouse assistant. Always call a tool to look things up. Answer briefly in German."

LAGER = {"schrauben": 42, "muttern": 7, "zangen": 3}
LIEFERTAGE = {"schrauben": 2, "muttern": 5, "zangen": 14}
PLAETZE = {"schrauben": "A1", "muttern": "A2", "zangen": "C7"}


def lagerbestand(artikel):
    return f"{artikel}: {LAGER[artikel.lower()]} Stück"


def lieferzeit(artikel):
    return f"{artikel}: {LIEFERTAGE[artikel.lower()]} Tage"


def lagerplatz(artikel):
    return f"{artikel}: Regal {PLAETZE[artikel.lower()]}"


WERKZEUGE = {
    "lagerbestand": (lagerbestand, "Liefert den aktuellen Bestand eines Artikels im Lager."),
    "lieferzeit": (lieferzeit, "Liefert die Lieferzeit eines Artikels in Tagen."),
    "lagerplatz": (lagerplatz, "Sagt, wo ein Artikel liegt, also in welchem Regal. Für jede Frage nach Ort, Platz oder Regal."),
}


def beschreiben(name, text):
    angaben = {"artikel": {"type": "string", "description": "Name des Artikels in der Mehrzahl"}}
    form = {"type": "object", "properties": angaben, "required": ["artikel"]}
    return {"type": "function", "function": {"name": name, "description": text, "parameters": form}}


def fragen(verlauf):
    anfrage = {
        "model": MODELL,
        "stream": False,
        "think": False,
        "options": {"temperature": 0, "num_predict": 200},
        "messages": verlauf,
        "tools": [beschreiben(name, text) for name, (_, text) in WERKZEUGE.items()],
    }
    paket = urllib.request.Request(MODELL_URL, json.dumps(anfrage).encode())
    with urllib.request.urlopen(paket, timeout=120) as antwort:
        return json.load(antwort)["message"]


def ausfuehren(name, angaben):
    if name not in WERKZEUGE:
        return f"Fehler: Werkzeug {name} gibt es nicht"
    try:
        return WERKZEUGE[name][0](**angaben)
    except (KeyError, TypeError) as fehler:
        return f"Fehler: {type(fehler).__name__} {fehler}"


def arbeiten(frage):
    verlauf = [{"role": "system", "content": AUFTRAG}, {"role": "user", "content": frage}]
    for runde in range(1, RUNDEN + 1):
        nachricht = fragen(verlauf)
        verlauf.append(nachricht)
        if not nachricht.get("tool_calls"):
            return nachricht["content"]
        for wunsch in nachricht["tool_calls"]:
            name, angaben = wunsch["function"]["name"], wunsch["function"]["arguments"]
            ergebnis = ausfuehren(name, angaben)
            print(f"Runde {runde}: {name} {angaben} -> {ergebnis}")
            verlauf.append({"role": "tool", "tool_name": name, "content": ergebnis})
    return f"Abgebrochen nach {RUNDEN} Runden."


if __name__ == "__main__":
    print("Antwort:", arbeiten(sys.argv[1]))

import asyncio
import json
import os
import sys
import urllib.request

from mcp import Client
from mcp.client.oauth import BearerAuth

MODELL_URL = os.environ.get("MODELL_URL", "http://modell.buero:11434/api/chat")
MODELL = os.environ.get("MODELL", "qwen3:1.7b")
WERKZEUG_URL = os.environ.get("WERKZEUG_URL", "http://gateway:3000/mcp")
RUNDEN = int(os.environ.get("AGENT_MAX_RUNDEN", "5"))
AUFTRAG = "You are a warehouse assistant. Always call a tool to look things up. Answer briefly in German."


def beschreiben(werkzeug):
    funktion = {"name": werkzeug.name, "description": werkzeug.description, "parameters": werkzeug.input_schema}
    return {"type": "function", "function": funktion}


def fragen(verlauf, werkzeuge):
    anfrage = {
        "model": MODELL,
        "stream": False,
        "think": False,
        "options": {"temperature": 0, "num_predict": 200},
        "messages": verlauf,
        "tools": werkzeuge,
    }
    paket = urllib.request.Request(MODELL_URL, json.dumps(anfrage).encode())
    with urllib.request.urlopen(paket, timeout=120) as antwort:
        return json.load(antwort)["message"]


async def ausfuehren(ausgabe, name, angaben):
    ergebnis = await ausgabe.call_tool(name, angaben)
    text = " ".join(teil.text for teil in ergebnis.content)
    return f"Fehler: {text}" if ergebnis.is_error else text


async def arbeiten(frage, ausgabe):
    werkzeuge = [beschreiben(w) for w in (await ausgabe.list_tools()).tools]
    verlauf = [{"role": "system", "content": AUFTRAG}, {"role": "user", "content": frage}]
    for runde in range(1, RUNDEN + 1):
        nachricht = fragen(verlauf, werkzeuge)
        verlauf.append(nachricht)
        if not nachricht.get("tool_calls"):
            return nachricht["content"]
        for wunsch in nachricht["tool_calls"]:
            name, angaben = wunsch["function"]["name"], wunsch["function"]["arguments"]
            ergebnis = await ausfuehren(ausgabe, name, angaben)
            print(f"Runde {runde}: {name} {angaben} -> {ergebnis}")
            verlauf.append({"role": "tool", "tool_name": name, "content": ergebnis})
    return f"Abgebrochen nach {RUNDEN} Runden."


async def main():
    ausweis = BearerAuth(open("/ausweis/token").read(), allow_insecure_http=True)
    async with Client(WERKZEUG_URL, auth=ausweis) as ausgabe:
        print("Antwort:", await arbeiten(sys.argv[1], ausgabe))


if __name__ == "__main__":
    asyncio.run(main())

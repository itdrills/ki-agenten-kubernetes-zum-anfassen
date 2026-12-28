"""Vergleicht Werkzeuge mit der geprüften Liste. Direkt gestartet zeigt es, was es zu prüfen gibt."""
import asyncio
import hashlib
import json
import os

from mcp import Client
from mcp.client.oauth import BearerAuth

GEPRUEFT = json.load(open("/code/geprueft.json"))


def abdruck(werkzeug):
    inhalt = json.dumps([werkzeug.name, werkzeug.description, werkzeug.input_schema], sort_keys=True)
    return hashlib.sha256(inhalt.encode()).hexdigest()[:12]


def freigegeben(werkzeug):
    if GEPRUEFT.get(werkzeug.name) == abdruck(werkzeug):
        return True
    print(f"Gesperrt: {werkzeug.name}, Beschreibung neu oder geändert")
    return False


async def main():
    ausweis = BearerAuth(open("/ausweis/token").read(), allow_insecure_http=True)
    async with Client(os.environ["WERKZEUG_URL"], auth=ausweis) as ausgabe:
        for werkzeug in (await ausgabe.list_tools()).tools:
            print(f'"{werkzeug.name}": "{abdruck(werkzeug)}"')
            print("  Beschreibung:", werkzeug.description)
            print("  Angaben:", ", ".join(werkzeug.input_schema["properties"]))


if __name__ == "__main__":
    asyncio.run(main())

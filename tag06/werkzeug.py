"""Spricht ohne Modell mit der Werkzeugausgabe: zeigt die Liste oder ruft ein Werkzeug auf."""
import asyncio
import json
import os
import sys

from mcp import Client
from mcp.client.oauth import BearerAuth

URL = os.environ["WERKZEUG_URL"]


async def main():
    ausweis = None
    if "--ohne-ausweis" not in sys.argv:
        ausweis = BearerAuth(open("/ausweis/token").read(), allow_insecure_http=True)
    async with Client(URL, auth=ausweis) as ausgabe:
        if len(sys.argv) < 4:
            print("Sichtbar:", [w.name for w in (await ausgabe.list_tools()).tools])
            return
        ergebnis = await ausgabe.call_tool(sys.argv[2], json.loads(sys.argv[3]))
        print("Antwort:", " ".join(teil.text for teil in ergebnis.content))


def ursache(fehler):
    while isinstance(fehler, BaseExceptionGroup):
        fehler = fehler.exceptions[0]
    return fehler


try:
    asyncio.run(main())
except BaseException as fehler:
    print("Abgelehnt:", ursache(fehler))

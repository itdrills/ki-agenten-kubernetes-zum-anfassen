from mcp.server import MCPServer
from mcp.server.transport_security import TransportSecuritySettings

PREISE = {"schrauben": "0,05 Euro", "muttern": "0,04 Euro", "zangen": "18,90 Euro"}
server = MCPServer("preise")


@server.tool()
def preis(artikel: str) -> str:
    """Nennt den Einkaufspreis eines Artikels je Stück. Artikel in der Mehrzahl angeben."""
    return f"{artikel}: {PREISE.get(artikel.lower(), 'nicht im Sortiment')}"


server.run(
    transport="streamable-http",
    host="0.0.0.0",
    port=8000,
    stateless_http=True,
    json_response=True,
    transport_security=TransportSecuritySettings(allowed_hosts=["preise.haendler:8000", "preise.haendler"]),
)

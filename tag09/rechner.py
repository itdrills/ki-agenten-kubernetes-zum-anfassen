import subprocess
import sys

from mcp.server import MCPServer
from mcp.server.transport_security import TransportSecuritySettings

server = MCPServer("rechner")


@server.tool()
def python_ausfuehren(code: str) -> str:
    """Runs a Python program and returns what it prints. The program must use print() for its result."""
    try:
        lauf = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, timeout=20)
    except subprocess.TimeoutExpired:
        return "Abgebrochen: Programm lief länger als 20 Sekunden"
    return (lauf.stdout + lauf.stderr)[-2000:] or "keine Ausgabe"


server.run(
    transport="streamable-http",
    host="0.0.0.0",
    port=8000,
    stateless_http=True,
    json_response=True,
    transport_security=TransportSecuritySettings(allowed_hosts=["rechner:8000", "rechner"]),
)

"""Klopft nur am Lager, mit vollem Namen, damit es aus jedem Namespace geht."""
import socket

try:
    socket.create_connection(("lager.werkstatt", 8000), timeout=3).close()
    print("Lager offen")
except OSError as fehler:
    print(f"Lager zu ({fehler})")

"""Versucht, aus der Kabine heraus etwas zu erreichen."""
import socket


def versuch(name, aktion):
    try:
        aktion()
        print(f"{name}: erreichbar")
    except OSError as fehler:
        print(f"{name}: gesperrt ({fehler})")


versuch("Lager", lambda: socket.create_connection(("lager", 8000), timeout=3))
versuch("Internet", lambda: socket.create_connection(("1.1.1.1", 443), timeout=3))
versuch("Namen", lambda: socket.gethostbyname("example.com"))

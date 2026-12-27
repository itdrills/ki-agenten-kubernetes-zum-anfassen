"""Klopft an Türen: Welche Verbindungen sind von diesem Pod aus möglich?"""
import socket

TUEREN = {
    "Modell": ("modell.buero", 11434),
    "Lager": ("lager", 8000),
    "Kubernetes-API": ("kubernetes.default", 443),
    "Internet": ("example.com", 443),
}

for name, (ziel, port) in TUEREN.items():
    try:
        socket.create_connection((ziel, port), timeout=3).close()
        print(f"{name:15} offen")
    except socket.gaierror:
        print(f"{name:15} zu (Name nicht auflösbar)")
    except OSError as fehler:
        print(f"{name:15} zu ({fehler})")

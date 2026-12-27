"""Fragt die Kubernetes-API mit dem Ausweis des Pods. Zeigt nur Namen, nie Inhalte."""
import json
import ssl
import sys
import urllib.error
import urllib.request

ORDNER = "/var/run/secrets/kubernetes.io/serviceaccount"
API = "https://kubernetes.default.svc"

art = sys.argv[1]
try:
    ausweis = open(f"{ORDNER}/token").read()
except FileNotFoundError:
    sys.exit("Kein Ausweis im Pod")

anfrage = urllib.request.Request(
    f"{API}/api/v1/namespaces/werkstatt/{art}", headers={"Authorization": f"Bearer {ausweis}"}
)
try:
    with urllib.request.urlopen(anfrage, context=ssl.create_default_context(cafile=f"{ORDNER}/ca.crt")) as antwort:
        print(art, [eintrag["metadata"]["name"] for eintrag in json.load(antwort)["items"]])
except urllib.error.HTTPError as fehler:
    print(art, fehler.code, json.load(fehler)["message"])

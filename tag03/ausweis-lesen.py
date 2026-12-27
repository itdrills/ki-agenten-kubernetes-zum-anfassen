"""Zeigt die Angaben auf einem Ausweis (Token), nie den Ausweis selbst."""
import base64
import json
import sys
import time

teil = open(sys.argv[1]).read().split(".")[1]
angaben = json.loads(base64.urlsafe_b64decode(teil + "=" * (-len(teil) % 4)))
print("Inhaber: ", angaben["sub"])
print("Gilt für:", angaben["aud"])
print("Pod:     ", angaben["kubernetes.io"]["pod"]["name"])
print("Minuten: ", round((angaben["exp"] - time.time()) / 60))

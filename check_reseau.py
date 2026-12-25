import json
import socket
import time

with open("cibles.json", "r", encoding="utf-8") as f:
    cibles = json.load(f)

print("--- Contrôle de connectivité réseau (via cibles.json) ---")
for cible in cibles:
    nom, hote, port = cible["nom"], cible["hote"], cible["port"]
    debut = time.time()
    try:
        with socket.create_connection((hote, port), timeout=2):
            latence = round((time.time() - debut) * 1000, 2)
            print(f"[OK] {nom} ({hote}:{port}) -> {latence} ms")
    except Exception:
        print(f"[KO] {nom} ({hote}:{port}) -> Injoignable ou timeout")

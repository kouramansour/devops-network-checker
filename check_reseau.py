import socket
import time

cibles = [
    ("Cloudflare DNS", "1.1.1.1", 443),
    ("Google DNS", "8.8.8.8", 443),
    ("GitHub SSH", "github.com", 22),
]

print("--- Contrôle de connectivité réseau ---")
for nom, hote, port in cibles:
    debut = time.time()
    try:
        with socket.create_connection((hote, port), timeout=3):
            latence = round((time.time() - debut) * 1000, 2)
            print(f"[OK] {nom} ({hote}:{port}) -> {latence} ms")
    except Exception as e:
        print(f"[KO] {nom} ({hote}:{port}) -> Erreur : {e}")

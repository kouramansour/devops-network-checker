import json
import socket
import time
from http.server import BaseHTTPRequestHandler, HTTPServer

def collecter_metriques():
    with open("cibles.json", "r", encoding="utf-8") as f:
        cibles = json.load(f)

    lignes = [
        "# HELP network_target_up Disponibilite TCP de la cible (1 = OK, 0 = KO)",
        "# TYPE network_target_up gauge",
        "# HELP network_latency_ms Latence de connexion TCP en millisecondes",
        "# TYPE network_latency_ms gauge",
    ]

    for cible in cibles:
        nom, hote, port = cible["nom"], cible["hote"], cible["port"]
        debut = time.time()
        try:
            with socket.create_connection((hote, port), timeout=2):
                latence = round((time.time() - debut) * 1000, 2)
                lignes.append(f'network_target_up{{nom="{nom}",hote="{hote}",port="{port}"}} 1')
                lignes.append(f'network_latency_ms{{nom="{nom}",hote="{hote}",port="{port}"}} {latence}')
        except Exception:
            lignes.append(f'network_target_up{{nom="{nom}",hote="{hote}",port="{port}"}} 0')
            lignes.append(f'network_latency_ms{{nom="{nom}",hote="{hote}",port="{port}"}} -1')

    return "\n".join(lignes) + "\n"

class MetricsHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/metrics":
            contenu = collecter_metriques().encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; version=0.0.4; charset=utf-8")
            self.end_headers()
            self.wfile.write(contenu)
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        return

if __name__ == "__main__":
    print("Exporteur Prometheus demarre sur le port 8000 (/metrics)...")
    HTTPServer(("0.0.0.0", 8000), MetricsHandler).serve_forever()

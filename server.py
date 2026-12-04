#!/usr/bin/env python3
"""
Servidor HTTP local y puente TLS para Flip Clock en iOS 9.3.5.

Uso:
    python3 server.py [puerto]

Por defecto escucha en 0.0.0.0:8080, sirve archivos estáticos del directorio
actual (index.html) y expone /api/weather como proxy HTTP -> HTTPS hacia
Open-Meteo para evitar errores de certificados TLS antiguos en Safari iOS 9.
"""

import http.server
import socketserver
import sys
import urllib.error
import urllib.parse
import urllib.request


class FlipClockHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/api/weather":
            self.handle_weather_proxy(parsed.query)
            return
        super().do_GET()

    def handle_weather_proxy(self, query_string):
        params = urllib.parse.parse_qs(query_string)
        lat = params.get("latitude", ["-32.9247"])[0]
        lon = params.get("longitude", ["-71.5194"])[0]

        upstream_url = (
            "https://api.open-meteo.com/v1/forecast"
            f"?latitude={urllib.parse.quote(lat)}"
            f"&longitude={urllib.parse.quote(lon)}"
            "&current_weather=true&hourly=temperature_2m,weathercode,windspeed_10m,is_day&daily=weathercode,temperature_2m_max,temperature_2m_min&forecast_days=4&timezone=auto"
        )

        try:
            req = urllib.request.Request(
                upstream_url,
                headers={"User-Agent": "FlipClock-iPad-Bridge/1.0"},
            )
            with urllib.request.urlopen(req, timeout=10) as resp:
                body = resp.read()
                self.send_response(resp.status)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.send_header("Access-Control-Allow-Origin", "*")
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                self.wfile.write(body)
        except urllib.error.HTTPError as err:
            self.send_error(err.code, f"Error upstream Open-Meteo: {err.reason}")
        except Exception as err:
            self.send_error(502, f"Error conectando con Open-Meteo: {err}")


def main():
    port = 8080
    if len(sys.argv) > 1:
        port = int(sys.argv[1])

    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.ThreadingTCPServer(("0.0.0.0", port), FlipClockHandler) as httpd:
        print(f"Flip Clock + Proxy escuchando en http://0.0.0.0:{port}")
        print("Abre http://<IP-LOCAL-DE-TU-EQUIPO>:" + str(port) + " en Safari del iPad.")
        print("En Ajustes de la web puedes usar '/api/weather' como proxy local.")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServidor detenido.")


if __name__ == "__main__":
    main()

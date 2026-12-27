"""Contoh paling kecil untuk jenis "python". Tidak butuh pustaka tambahan."""
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Kunci API dibaca seperti ini, jangan ditulis di dalam kode:
        ada_kunci = "OPENAI_API_KEY" in os.environ
        isi = json.dumps({"pesan": "Halo dari kyServe", "kunci_terisi": ada_kunci}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(isi)))
        self.end_headers()
        self.wfile.write(isi)


# HOST dan PORT diisi oleh kyServe
ThreadingHTTPServer((os.environ["HOST"], int(os.environ["PORT"])), Handler).serve_forever()

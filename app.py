#!/usr/bin/env python3
"""
Limbus Company — Identity Randomizer
Launcher: starts a local HTTP server and opens the randomizer in the browser.

Requirements: Python 3.6+ (no third-party libraries needed)
Usage:        python app.py
"""
import os
import sys
import threading
import webbrowser
import socket
import http.server
import socketserver

# -- Settings ------------------------------------------------------------------
DEFAULT_PORT = 5050
DIR   = os.path.dirname(os.path.abspath(__file__))
INDEX = "index.html"


# -- Silent HTTP handler (suppresses request logs in the console) --------------
class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIR, **kwargs)

    def log_message(self, fmt, *args):
        pass  # suppress all HTTP request logs


# -- Reusable TCP server bound to localhost only --------------------------------
# Binding to "localhost" (127.0.0.1) ensures the server is only reachable
# from this machine and is NOT exposed to the local network (LAN / Wi-Fi).
class LocalServer(socketserver.TCPServer):
    allow_reuse_address = True  # must be a class attribute (set before bind())


# -- Find a free TCP port ------------------------------------------------------
def find_free_port(start: int = DEFAULT_PORT) -> int:
    for port in range(start, start + 100):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            if s.connect_ex(("localhost", port)) != 0:
                return port
    return start


# -- Entry point ---------------------------------------------------------------
def main():
    # Verify that index.html exists in the same directory as app.py
    if not os.path.isfile(os.path.join(DIR, INDEX)):
        print(f"[Error] {INDEX!r} not found next to app.py!")
        input("Нажмите Enter / Press Enter to exit...")
        sys.exit(1)

    port = find_free_port()
    url  = f"http://localhost:{port}/{INDEX}"

    # Start the server in a daemon thread (stops automatically when main thread exits)
    server = LocalServer(("localhost", port), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    print("=" * 52)
    print("  Limbus Company - Identity Randomizer")
    print("=" * 52)
    print(f"  Server: {url}")
    print()
    print("  Opening in browser...")
    webbrowser.open(url)
    print()
    print("  Press Ctrl+C or Enter to stop.")
    print("=" * 52)

    try:
        input()
    except KeyboardInterrupt:
        pass
    finally:
        server.shutdown()
        print("\n  Server stopped.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""A playful terminal-style romantic surprise for Tehniyat."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import os, threading, time, webbrowser

ROOT = Path(__file__).resolve().parent
PORT = 8765


def type_line(text, delay=0.018):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()


def main():
    os.chdir(ROOT)
    print("\033[2J\033[H", end="")
    green = "\033[92m"
    dim = "\033[32m"
    reset = "\033[0m"
    print(green + r"""
  _      _____  _    _ ______   _______ ____  
 | |    / ____|| |  | |  ____| |__   __/ __ \ 
 | |   | |     | |__| | |__       | | | |  | |
 | |   | |     |  __  |  __|      | | | |  | |
 | |___| |____ | |  | | |____     | | | |__| |
 |______\_____||_|  |_|______|    |_|  \____/
""" + reset)
    print(dim + "[SYSTEM] Establishing secure heart-to-heart connection..." + reset)
    steps = [
        "[ OK ] Initializing LOVE.exe",
        "[ OK ] Loading memories",
        "[ OK ] Checking heart connection",
        "[ OK ] Preparing a special message",
        "[ OK ] Surprise sequence ready",
    ]
    for step in steps:
        type_line(green + step + reset, 0.012)
        time.sleep(0.45)
    type_line("\n>>> ACCESS GRANTED: A MESSAGE FOR TEHNIYAT <<<\n", 0.035)

    handler = lambda *args, **kwargs: SimpleHTTPRequestHandler(*args, directory=str(ROOT), **kwargs)
    try:
        server = ThreadingHTTPServer(("127.0.0.1", PORT), handler)
    except OSError:
        print("The local preview port is busy. Close the other preview and try again.")
        input("Press Enter to exit...")
        return
    threading.Thread(target=server.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{PORT}/index.html"
    print("\nOpening your surprise in the browser...")
    webbrowser.open(url)
    print("\nIf the browser does not open automatically, visit: " + url)
    print("Keep this terminal window open while the surprise is playing.")
    print("Press Ctrl+C here when you are finished.\n")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nClosing the surprise. Take care! ❤️")
    finally:
        server.shutdown()
        server.server_close()

if __name__ == "__main__":
    main()

from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from functools import partial
import webbrowser

if __name__ == '__main__':
    directory = str(Path(__file__).resolve().parent / 'dist')
    server = ThreadingHTTPServer(('127.0.0.1', 8765), partial(SimpleHTTPRequestHandler, directory=directory))
    print('Roadster game: http://127.0.0.1:8765 — keep this window open. Ctrl+C stops the server.')
    webbrowser.open('http://127.0.0.1:8765')
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.server_close()

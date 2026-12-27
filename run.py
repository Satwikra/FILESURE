"""Windows launcher. Only listen on the local machine."""

import webbrowser

from waitress import create_server

from app import app

if __name__ == "__main__":
    server = create_server(app, host="127.0.0.1", port=5050)
    url = "http://127.0.0.1:5050/"
    print(f"Open {url}  |  Ctrl+C stops the local server.", flush=True)
    webbrowser.open(url)
    server.run()

from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import webbrowser


PAGE = "password-generator.html"
DIRECTORY = Path(__file__).resolve().parent


class ProjectHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(DIRECTORY), **kwargs)

    def do_GET(self):
        if self.path == "/":
            self.send_response(302)
            self.send_header("Location", "/" + PAGE)
            self.end_headers()
            return
        if self.path.split("?", 1)[0] != "/" + PAGE:
            self.send_error(404)
            return
        super().do_GET()

    def log_message(self, format, *args):
        pass


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 0), ProjectHandler) as server:
        url = "http://127.0.0.1:{}/".format(server.server_address[1])
        print("Password Generator running at {}".format(url), flush=True)
        print("Keep this window open while using the project. Press Ctrl+C to stop.", flush=True)
        webbrowser.open(url)
        server.serve_forever()
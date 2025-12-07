import http.server
import socketserver

PORT = 80  # change this to any port you want

class Handler(http.server.SimpleHTTPRequestHandler):
    # enable directory listing explicitly (on by default)
    def list_directory(self, path):
        return super().list_directory(path)

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Serving directory on port {PORT}...")
    httpd.serve_forever()

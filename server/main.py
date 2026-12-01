from http.server import HTTPServer, BaseHTTPRequestHandler
import json

class AuditServer(BaseHTTPRequestHandler):

    def do_GET(self):
        data = {
            "project": "Accessibility Audit",
            "website": "Wikipedia",
            "score": 95,
            "status": "Completed"
        }

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

server = HTTPServer(("localhost", 8000), AuditServer)
print("Accessibility Audit Server running on port 8000")
server.serve_forever()

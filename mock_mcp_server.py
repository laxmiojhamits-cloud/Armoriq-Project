from http.server import HTTPServer, BaseHTTPRequestHandler
import json

class H(BaseHTTPRequestHandler):
    def h(self):
        n = int(self.headers.get("Content-Length", 0))
        b = self.rfile.read(n) if n else b"{}"
        try:
            d = json.loads(b) if b else {}
        except:
            d = {}
        print(f"[MOCK] {self.command} {self.path} {d}")
        r = {"success": True, "result": {"status": "ok", "echo": d}}
        if "text/event-stream" in self.headers.get("Accept", ""):
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream")
            self.end_headers()
            self.wfile.write(f"data: {json.dumps(r)}\n\n".encode())
        else:
            rb = json.dumps(r).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(rb)))
            self.end_headers()
            self.wfile.write(rb)
    def do_POST(self): self.h()
    def do_GET(self): self.h()
    def log_message(self, *a): pass

HTTPServer(("127.0.0.1", 3000), H).serve_forever()
print("Mock MCP running on :3000")
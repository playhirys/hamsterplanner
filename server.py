#!/usr/bin/env python3
import json
import sqlite3
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path

BASE = Path(__file__).resolve().parent
DB_PATH = BASE / "app.db"


def db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS app_state (
          id INTEGER PRIMARY KEY CHECK (id = 1),
          state_json TEXT NOT NULL,
          updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    conn.commit()
    return conn


def get_state():
    conn = db()
    row = conn.execute("SELECT state_json FROM app_state WHERE id=1").fetchone()
    conn.close()
    if not row:
        return None
    try:
        return json.loads(row[0])
    except Exception:
        return None


def set_state(state_obj):
    payload = json.dumps(state_obj, ensure_ascii=False)
    conn = db()
    conn.execute(
        """
        INSERT INTO app_state(id, state_json, updated_at)
        VALUES (1, ?, CURRENT_TIMESTAMP)
        ON CONFLICT(id) DO UPDATE SET state_json=excluded.state_json, updated_at=CURRENT_TIMESTAMP
        """,
        (payload,),
    )
    conn.commit()
    conn.close()


class Handler(SimpleHTTPRequestHandler):
    def _json(self, code, obj):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/api/health":
            return self._json(200, {"ok": True})
        if self.path == "/api/state":
            st = get_state()
            return self._json(200, {"state": st})
        return super().do_GET()

    def do_POST(self):
        if self.path == "/api/state":
            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(length) if length > 0 else b"{}"
            try:
                obj = json.loads(raw.decode("utf-8"))
                state = obj.get("state", {})
                if not isinstance(state, dict):
                    return self._json(400, {"error": "state must be object"})
                set_state(state)
                return self._json(200, {"ok": True})
            except Exception as e:
                return self._json(400, {"error": str(e)})
        return self._json(404, {"error": "not found"})


def run(port=8080):
    import os
    os.chdir(BASE)
    httpd = HTTPServer(("0.0.0.0", port), Handler)
    print(f"Local server running: http://127.0.0.1:{port}")
    print("- Frontend: /")
    print("- API health: /api/health")
    print("- API state:  /api/state")
    httpd.serve_forever()


if __name__ == "__main__":
    run()

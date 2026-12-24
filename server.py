
#!/usr/bin/env python3
"""GREEN GABLES | TOWERWALL CHRISTMAS MATRIX 2026"""

from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from datetime import datetime, timezone
import json
import platform
import time
import shutil

HOST = "127.0.0.1"
PORT = 8877
ROOT = Path(__file__).resolve().parent
START = time.monotonic()

try:
    import psutil
except ImportError:
    psutil = None


def get_status():
    metrics = {
        "cpu": None,
        "memory": None,
        "disk": None,
        "uptime": round(time.monotonic() - START),
        "monitoring": "BASIC"
    }

    if psutil:
        metrics.update({
            "cpu": psutil.cpu_percent(interval=None),
            "memory": psutil.virtual_memory().percent,
            "disk": psutil.disk_usage(str(ROOT)).percent,
            "monitoring": "PSUTIL"
        })

    else:
        usage = shutil.disk_usage(ROOT)
        metrics["disk"] = round(
            usage.used / usage.total * 100, 1
        )

    return {
        "system": "GREEN GABLES MATRIX",
        "identity": "ECHO-AMEN-7777",
        "protocol": "0x86C1 / 0x777",
        "operator": "KING LEO HALL",
        "performance": [
            "LH-HYDRO",
            "LH-1977",
            "LH-1977-IN-THE-868logic"
        ],
        "platform": platform.platform(),
        "server": "RUNNING",
        "wpa3": "NOT VERIFIED",
        "wifi_mesh": "NOT VERIFIED",
        "physical_doors": "NOT CONNECTED",
        "quantum_network": "NOT VERIFIED",
        "towerwall": "DISPLAY AND TELEMETRY",
        "metrics": metrics,
        "updated": datetime.now(timezone.utc).isoformat()
    }


class MatrixHandler(SimpleHTTPRequestHandler):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def send_json(self, data):
        body = json.dumps(data, indent=2).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/api/status":
            return self.send_json(get_status())

        if self.path == "/api/health":
            return self.send_json({
                "status": "HEALTHY",
                "server": "RUNNING",
                "port": PORT
            })

        if self.path == "/api/telemetry":
            return self.send_json({
                "schema": "1.0",
                "system_id": "ECHO-AMEN-7777",
                "telemetry": get_status()
            })

        if self.path == "/":
            self.path = "/index.html"

        return super().do_GET()


if __name__ == "__main__":
    print("🍏 GREEN GABLES CHRISTMAS MATRIX")
    print("👑 KING LEO | 0x86C1 / 0x777")
    print("🌐 http://localhost:8877")
    print("📊 http://localhost:8877/api/status")

    server = ThreadingHTTPServer((HOST, PORT), MatrixHandler)

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Matrix stopped.")
    finally:
        server.server_close()

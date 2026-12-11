
import json
import os
import platform
import socket
import ssl
import subprocess
import time

from datetime import datetime, timezone
from pathlib import Path

import psutil


# 🍏 ECHO-AMEN-7777
# GODS ARMOR APPLE — DREAMER 2.0
# READ-ONLY MACOS TELEMETRY BRIDGE

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_FILE = BASE_DIR / "telemetry.json"


def run_cmd(command):
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=5,
            check=False
        )
        return {
            "available": result.returncode == 0,
            "output": (result.stdout or result.stderr).strip()
        }
    except Exception as exc:
        return {
            "available": False,
            "output": str(exc)
        }


def collect_telemetry():
    now = datetime.now(timezone.utc).isoformat()

    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("/")
    cpu = psutil.cpu_percent(interval=1)

    uptime = int(time.time() - psutil.boot_time())

    # SYSTEM INFORMATION
    system = {
        "platform": platform.system(),
        "os_version": platform.mac_ver()[0],
        "architecture": platform.machine(),
        "cpu_percent": cpu,
        "cpu_cores_physical": psutil.cpu_count(logical=False),
        "cpu_cores_logical": psutil.cpu_count(logical=True),
        "memory_percent": memory.percent,
        "memory_used_gib": round(memory.used / 1024**3, 2),
        "memory_total_gib": round(memory.total / 1024**3, 2),
        "disk_percent": disk.percent,
        "disk_used_gib": round(disk.used / 1024**3, 2),
        "disk_total_gib": round(disk.total / 1024**3, 2),
        "uptime_seconds": uptime
    }

    # FIREWALL — READ ONLY
    firewall_path = (
        "/usr/libexec/ApplicationFirewall/socketfilterfw"
    )

    if Path(firewall_path).exists():
        firewall = {
            "global_state": run_cmd(
                [firewall_path, "--getglobalstate"]
            ),
            "stealth_mode": run_cmd(
                [firewall_path, "--getstealthmode"]
            )
        }
    else:
        firewall = {
            "global_state": {
                "available": False,
                "output": "Firewall utility unavailable"
            },
            "stealth_mode": {
                "available": False,
                "output": "Unknown"
            }
        }

    # NETWORK — COUNTS ONLY
    interfaces = psutil.net_if_stats()

    network = {
        "interfaces_total": len(interfaces),
        "interfaces_up": sum(
            1 for item in interfaces.values() if item.isup
        ),
        "established_connections": None,
        "listening_ports_count": None,
        "inspection_status": "unknown"
    }

    try:
        connections = psutil.net_connections(kind="inet")

        network["established_connections"] = sum(
            1 for item in connections
            if item.status == psutil.CONN_ESTABLISHED
        )

        network["listening_ports_count"] = len({
            item.laddr.port
            for item in connections
            if item.status == psutil.CONN_LISTEN and item.laddr
        })

        network["inspection_status"] = "available"

    except psutil.AccessDenied:
        network["inspection_status"] = "permission_restricted"
    except Exception as exc:
        network["inspection_status"] = "error: " + str(exc)

    # CRYPTOGRAPHY — CAPABILITY HINTS ONLY
    context = ssl.create_default_context()
    cipher_names = [
        item["name"]
        for item in context.get_ciphers()
    ]

    pq_hints = [
        name for name in cipher_names
        if any(term in name.upper()
               for term in ("MLKEM", "KYBER", "HYBRID", "PQ"))
    ]

    cryptography = {
        "python_ssl_library": ssl.OPENSSL_VERSION,
        "default_cipher_count": len(cipher_names),
        "post_quantum_cipher_hints": pq_hints,
        "post_quantum_status": "NOT_VERIFIED"
    }

    return {
        "schema_version": "2.0",
        "system_id": "ECHO-AMEN-7777",
        "project": "GREEN-GABLES-APPLE-TOWERWALL",
        "engine": "DREAMER-2.0",
        "updated_at": now,
        "collection_mode": "READ_ONLY",
        "system": system,
        "firewall": firewall,
        "network": network,
        "cryptography": cryptography,
        "privacy": {
            "hostname_exported": False,
            "ip_addresses_exported": False,
            "process_names_exported": False
        }
    }


def save_telemetry(data):
    temporary_file = OUTPUT_FILE.with_suffix(".tmp")

    with temporary_file.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)
        file.write("\n")

    os.replace(temporary_file, OUTPUT_FILE)


def main():
    try:
        data = collect_telemetry()
        save_telemetry(data)

        print("\n🍏 ECHO-AMEN-7777 — DREAMER 2.0")
        print("💚 Telemetry collection complete")
        print("💜 Read-only mode active")
        print(f"CPU: {data['system']['cpu_percent']}%")
        print(f"RAM: {data['system']['memory_percent']}%")
        print(f"Disk: {data['system']['disk_percent']}%")
        print(f"Network: {data['network']['inspection_status']}")
        print(f"Firewall: {data['firewall']['global_state']['output']}")
        print(f"\nJSON BRIDGE: {OUTPUT_FILE}")
        print("Telemetry saved successfully.")

    except Exception as exc:
        print(f"Telemetry error: {exc}")


if __name__ == "__main__":
    main()

# ==================================================
# ECHO-AMEN-7777 | GREEN ARMOR MASTER PROTOCOL
# ==================================================

SYSTEM_ID = "ECHO-AMEN-7777"
MASTER_PROTOCOL = "10#3#10"
GLORY_MODE = "1-9-7-7"

SECURITY_PROTOCOLS = {
    "identity_validation": True,
    "read_only_monitoring": True,
    "telemetry_validation": True,
    "timestamp_verification": True,
    "integrity_monitoring": True,
    "network_monitoring": True,
    "alert_detection": True,
    "audit_logging": True,
    "recovery_readiness": True,
}

SECURITY_MODE = "READ_ONLY"
ARMOR_COLOR = "#39FF14"

def green_armor_status():
    return {
        "system": SYSTEM_ID,
        "master_protocol": MASTER_PROTOCOL,
        "glory_mode": GLORY_MODE,
        "security_mode": SECURITY_MODE,
        "protocols": SECURITY_PROTOCOLS,
        "status": "MONITORING CONFIGURED",
        "verified": False,
        "note": "Actual security controls require testing."
    }

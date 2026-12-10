import os
import platform
import socket
import ssl
import subprocess
import time
import psutil

GREEN = "\033[92m"
BOLD_GREEN = "\033[1;92m"
DIM_GREEN = "\033[32m"
RESET = "\033[0m"


def header(title: str) -> None:
    print(f"\n{BOLD_GREEN}🍏 [GREEN ARMOR] {title}{RESET}")
    print(f"{DIM_GREEN}{'=' * 54}{RESET}")


def run_cmd(cmd: list[str]) -> str:
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=5)
        out = (res.stdout or res.stderr or "").strip()
        return out if out else "(no output)"
    except Exception as exc:
        return f"(unavailable: {exc})"


def main() -> None:
    header("01 • MACOS TELEMETRY")
    vm = psutil.virtual_memory()
    disk = psutil.disk_usage("/")
    load1, load5, load15 = os.getloadavg()
    uptime_sec = max(0, int(time.time() - psutil.boot_time()))
    hours, rem = divmod(uptime_sec, 3600)
    mins, secs = divmod(rem, 60)

    print(f"{GREEN}Host / OS       : {socket.gethostname()} | macOS {platform.mac_ver()[0]} ({platform.machine()}){RESET}")
    print(f"{GREEN}Uptime          : {hours}h {mins}m {secs}s{RESET}")
    print(f"{GREEN}CPU Cores       : {psutil.cpu_count(logical=False)} physical / {psutil.cpu_count(logical=True)} logical{RESET}")
    print(f"{GREEN}Load (1/5/15m)  : {load1:.2f} / {load5:.2f} / {load15:.2f}{RESET}")
    print(f"{GREEN}CPU Usage       : {psutil.cpu_percent(interval=0.5):.1f}%{RESET}")
    print(f"{GREEN}Memory          : {vm.percent:.1f}% ({vm.used / (1024**3):.2f} GiB / {vm.total / (1024**3):.2f} GiB){RESET}")
    print(f"{GREEN}Root Disk (/)   : {disk.percent:.1f}% ({disk.used / (1024**3):.1f} GiB / {disk.total / (1024**3):.1f} GiB){RESET}")

    header("02 • FIREWALL VERIFICATION (READ-ONLY)")
    fw_path = "/usr/libexec/ApplicationFirewall/socketfilterfw"
    if os.path.exists(fw_path):
        print(f"{GREEN}Firewall State  : {run_cmd([fw_path, '--getglobalstate'])}{RESET}")
        print(f"{GREEN}Stealth Mode    : {run_cmd([fw_path, '--getstealthmode'])}{RESET}")
    else:
        print(f"{DIM_GREEN}Firewall State  : socketfilterfw not found at standard path{RESET}")

    header("03 • NETWORK INSPECTION")
    addrs = psutil.net_if_addrs()
    stats = psutil.net_if_stats()
    for iface, entries in addrs.items():
        is_up = stats[iface].isup if iface in stats else False
        ips = [e.address for e in entries if e.family in (socket.AF_INET, socket.AF_INET6)]
        if ips:
            state_label = "UP" if is_up else "DOWN"
            print(f"{GREEN}Interface {iface:<7} [{state_label}]: {', '.join(ips[:4])}{RESET}")

    try:
        conns = psutil.net_connections(kind="inet")
        listening = sorted({c.laddr.port for c in conns if c.status == psutil.CONN_LISTEN and c.laddr})
        established = sum(1 for c in conns if c.status == psutil.CONN_ESTABLISHED)
        print(f"{GREEN}Sockets         : {established} ESTABLISHED | {len(listening)} LISTEN -> {listening[:15]}{RESET}")
    except psutil.AccessDenied:
        print(f"{DIM_GREEN}Sockets         : restricted by macOS permissions (run `lsof -i -n -P` for user sockets){RESET}")

    header("04 • POST-QUANTUM & CRYPTO READINESS")
    print(f"{GREEN}Python SSL Lib  : {ssl.OPENSSL_VERSION}{RESET}")
    ctx = ssl.create_default_context()
    ciphers = [c.get("name") for c in ctx.get_ciphers() if c.get("name")]
    pq_hints = [name for name in ciphers if any(k in name.upper() for k in ("MLKEM", "KYBER", "HYBRID", "PQ"))]
    print(f"{GREEN}Default Ciphers : {len(ciphers)} available{RESET}")
    print(f"{GREEN}PQ Cipher Hint  : {', '.join(pq_hints) if pq_hints else 'Standard TLS ciphers active (no PQ cipher strings in default Python SSL context)'}{RESET}\n")


if __name__ == "__main__":
    main()

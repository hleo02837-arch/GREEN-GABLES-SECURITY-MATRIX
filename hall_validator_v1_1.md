#!/usr/bin/env python3
# ============================================================
# 🍏 🍏 🍏 GOD'S ARMOR APPLE TOWERWALL V1.1
# 🍏 ECHO-AMEN-7777 | LEOHALL ENGINE
# 🍏 GRACE • HOPE • LOUISE • SYNC
# ============================================================

import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Tuple

# GLOWING GOD'S ARMOR APPLE GREEN (#00E676) - NO RED
APPLE_GREEN = "#00E676"
GODS_ARMOR_APPLE = "#00E676"
GLOW_SHADOW = "0 0 10px #00E676, 0 0 22px #00E676"
ANSI_GLOW = "\033[1;38;2;0;230;118m"
ANSI_RESET = "\033[0m"

DIRECTIVE = "ECHO-AMEN-7777"
NETWORK = "lionetwork403"
DATABASE = "Leohall"

ALLOWED_NODES = {
    "LH-HYDRO",
    "LH-BELLEVILLE-77",
    "LH-197-in-the-868logic",
}

GREEN_LIGHTS = [
    "🍏 GRACE — GREEN LIGHT ON",
    "🍏 HOPE — GREEN LIGHT ON",
    "🍏 LOUISE — GREEN LIGHT ON",
    "🍏 GOD'S ARMOR APPLE — GREEN LIGHT ON",
]

AUDIT_FILE = Path("hall_audit_export.json")

_STRIP_NON_GREEN_ANSI_RE = re.compile(
    r"\033\[(?:31|91|41|101|38;2;(?:2(?:0[0-9]|1[0-9]|2[0-9]|3[0-9]|4[0-9]|5[0-5])|1[5-9][0-9]);[0-9]{1,3};[0-9]{1,3}m)"
)


def no_red(text: str) -> str:
    """Strip any red ANSI sequences before output."""
    return _STRIP_NON_GREEN_ANSI_RE.sub("", text)


def glow_text(label: str) -> str:
    return no_red(f"{ANSI_GLOW}{label}{ANSI_RESET}")


def color_flag(passed: bool) -> str:
    label = "🍏 PASS" if passed else "🍏 BLOCKED"
    return glow_text(label)


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


class HallPerformanceValidator:
    """GOD'S ARMOR APPLE TOWERWALL V1.1 - Full Validation Engine."""

    def __init__(self) -> None:
        self.audit_log: List[Dict[str, Any]] = []
        self.baselines: Dict[str, str] = {}

    def validate(self, prompt: str, output: str) -> str:
        return glow_text("🍏 🍏 🍏 GOD'S ARMOR APPLE GREEN LIGHTS")

    def glow_style(self) -> str:
        return f"color: {GODS_ARMOR_APPLE}; text-shadow: {GLOW_SHADOW};"

    def grace_lights(self) -> str:
        return "\n".join(glow_text(line) for line in GREEN_LIGHTS)

    @staticmethod
    def state_hash(payload: Dict[str, Any]) -> str:
        data = json.dumps(
            payload,
            sort_keys=True,
            separators=(",", ":"),
        ).encode("utf-8")
        return hashlib.sha256(data).hexdigest()

    def record(self, stage: str, passed: bool, details: Dict[str, Any]) -> Dict[str, Any]:
        result = {
            "directive": DIRECTIVE,
            "stage": stage,
            "passed": passed,
            "details": details,
            "timestamp": utc_now(),
        }
        self.audit_log.append(result)

        status = "🍏 GOD'S ARMOR APPLE PASS" if passed else "🍏 GOD'S ARMOR APPLE BLOCKED"
        print(glow_text(f"[{stage}] {status}"))
        return result

    # REGISTER TRUSTED BASELINE
    def register_baseline(self, config: Dict[str, Any]) -> str:
        node = config.get("node_id")
        if node not in ALLOWED_NODES:
            raise ValueError("Node not authorized")

        self.baselines[node] = self.state_hash(config)
        return self.baselines[node]

    # DM-01: IDENTITY VALIDATION
    def dm01_identity(self, config: Dict[str, Any]) -> Dict[str, Any]:
        passed = (
            config.get("node_id") in ALLOWED_NODES
            and config.get("network") == NETWORK
            and config.get("database") == DATABASE
        )
        return self.record("DM-01", passed, {
            "node_id": config.get("node_id"),
            "network": config.get("network"),
            "database": config.get("database"),
        })

    # DM-02: BASELINE INTEGRITY
    def dm02_integrity(self, config: Dict[str, Any]) -> Dict[str, Any]:
        node = config.get("node_id")
        actual = self.state_hash(config)
        expected = self.baselines.get(node) if isinstance(node, str) else None
        passed = expected is not None and actual == expected

        return self.record("DM-02", passed, {
            "node_id": node,
            "expected_sha256": expected,
            "actual_sha256": actual,
        })

    # DM-03: SECURITY BOUNDARIES
    def dm03_boundaries(self, config: Dict[str, Any]) -> Dict[str, Any]:
        required = (
            "glory_mode",
            "onyx_doctrine_enforced",
            "gods_armor",
            "apple_towerwall",
        )
        failed = [
            item for item in required
            if config.get(item) is not True
        ]
        return self.record("DM-03", not failed, {
            "failed_checks": failed,
        })

    # DM-04: TELEMETRY VALIDATION
    def dm04_telemetry(self, config: Dict[str, Any]) -> Dict[str, Any]:
        data = config.get("telemetry", {})
        if not isinstance(data, dict):
            data = {}

        try:
            latency = float(data["latency_ms"])
            jitter = float(data["jitter_ms"])
            loss = float(data["packet_loss_pct"])
            passed = (
                0 <= latency <= 250
                and 0 <= jitter <= 50
                and loss == 0
            )
        except (KeyError, TypeError, ValueError):
            latency = None
            jitter = None
            loss = None
            passed = False

        return self.record("DM-04", passed, {
            "latency_ms": latency,
            "jitter_ms": jitter,
            "packet_loss_pct": loss,
            "source": data.get("source", "UNVERIFIED"),
        })

    # EXPORT SECURITY AUDIT
    def export_audit(self) -> None:
        report = {
            "system": "GOD'S ARMOR APPLE TOWERWALL",
            "directive": DIRECTIVE,
            "database": DATABASE,
            "color": GODS_ARMOR_APPLE,
            "glow_style": self.glow_style(),
            "green_lights": GREEN_LIGHTS,
            "exported_at": utc_now(),
            "entries": self.audit_log,
        }
        AUDIT_FILE.write_text(
            json.dumps(report, indent=4),
            encoding="utf-8",
        )
        print(glow_text(f"🍏 AUDIT EXPORTED: {AUDIT_FILE}"))

    # RUN COMPLETE VALIDATION
    def run_full_suite(self, config: Dict[str, Any], export: bool = True) -> Dict[str, Any]:
        print(glow_text("\n🍏 🍏 🍏 GOD'S ARMOR APPLE TOWERWALL V1.1"))
        print(glow_text(f"🍏 {DIRECTIVE}"))
        print(self.grace_lights())
        print(glow_text("🍏 GRACE • HOPE • LOUISE • SYNC\n"))

        dm1 = self.dm01_identity(config)
        dm2 = self.dm02_integrity(config)
        dm3 = self.dm03_boundaries(config)
        dm4 = self.dm04_telemetry(config)
        results = [dm1, dm2, dm3, dm4]

        passed = all(item["passed"] for item in results)
        result_label = "🍏 GOD'S ARMOR APPLE PASS" if passed else "🍏 GOD'S ARMOR APPLE BLOCKED"

        print(glow_text(f"\nFINAL RESULT: {result_label}"))
        if export:
            self.export_audit()

        return {
            "node_id": config.get("node_id"),
            "validation_passed": passed,
            "stages": {
                "DM-01": dm1["passed"],
                "DM-02": dm2["passed"],
                "DM-03": dm3["passed"],
                "DM-04": dm4["passed"],
            },
            "audit_entries": len(self.audit_log),
        }


# DEMO CONFIGURATIONS (Example values only)
def build_demo_payload() -> Dict[str, Any]:
    return {
        "node_id": "LH-BELLEVILLE-77",
        "network": NETWORK,
        "database": DATABASE,
        "glory_mode": True,
        "onyx_doctrine_enforced": True,
        "gods_armor": True,
        "apple_towerwall": True,
        "telemetry": {
            "latency_ms": 42,
            "jitter_ms": 8,
            "packet_loss_pct": 0,
            "source": "DEMO DATA",
        },
    }


def build_failed_demo_payload() -> Dict[str, Any]:
    return {
        "node_id": "LH-BELLEVILLE-77",
        "network": NETWORK,
        "database": DATABASE,
        "glory_mode": True,
        "onyx_doctrine_enforced": True,
        "gods_armor": True,
        "apple_towerwall": True,
        "telemetry": {
            "latency_ms": 410,
            "jitter_ms": 95,
            "packet_loss_pct": 3,
            "source": "DEMO DRIFT TEST",
        },
    }


def build_boundary_failed_payload() -> Dict[str, Any]:
    return {
        "node_id": "LH-BELLEVILLE-77",
        "network": NETWORK,
        "database": DATABASE,
        "glory_mode": False,
        "onyx_doctrine_enforced": True,
        "gods_armor": True,
        "apple_towerwall": False,
        "telemetry": {
            "latency_ms": 410,
            "jitter_ms": 95,
            "packet_loss_pct": 3,
            "source": "DEMO BOUNDARY TEST",
        },
    }


def build_unauthorized_node_payload() -> Dict[str, Any]:
    return {
        "node_id": "LH-UNAUTHORIZED-99",
        "network": NETWORK,
        "database": DATABASE,
        "glory_mode": True,
        "onyx_doctrine_enforced": True,
        "gods_armor": True,
        "apple_towerwall": True,
        "telemetry": {
            "latency_ms": 42,
            "jitter_ms": 8,
            "packet_loss_pct": 0,
            "source": "DEMO UNAUTHORIZED NODE TEST",
        },
    }


def build_network_mismatch_payload() -> Dict[str, Any]:
    return {
        "node_id": "LH-BELLEVILLE-77",
        "network": "rogue_net_404",
        "database": DATABASE,
        "glory_mode": True,
        "onyx_doctrine_enforced": True,
        "gods_armor": True,
        "apple_towerwall": True,
        "telemetry": {
            "latency_ms": 42,
            "jitter_ms": 8,
            "packet_loss_pct": 0,
            "source": "DEMO NETWORK MISMATCH TEST",
        },
    }


def build_database_mismatch_payload() -> Dict[str, Any]:
    return {
        "node_id": "LH-BELLEVILLE-77",
        "network": NETWORK,
        "database": "WrongDB_99",
        "glory_mode": True,
        "onyx_doctrine_enforced": True,
        "gods_armor": True,
        "apple_towerwall": True,
        "telemetry": {
            "latency_ms": 42,
            "jitter_ms": 8,
            "packet_loss_pct": 0,
            "source": "DEMO DATABASE MISMATCH TEST",
        },
    }


def print_summary_table(rows: List[Tuple[str, Dict[str, Any]]]) -> None:
    print(glow_text("\n=== 🍏 🍏 🍏 GOD'S ARMOR APPLE GREEN LIGHTS SUMMARY ==="))
    print(glow_text(f"{'TEST CASE':<28} | {'DM-01':<9} | {'DM-02':<9} | {'DM-03':<9} | {'DM-04':<9} | {'FINAL'}"))
    print(glow_text("-" * 88))
    for name, summary in rows:
        st = summary["stages"]
        final_str = glow_text("🍏 PASS" if summary["validation_passed"] else "🍏 BLOCKED")
        line = (
            f"{glow_text(f'{name:<28}')} | "
            f"{color_flag(st['DM-01']):<24} | "
            f"{color_flag(st['DM-02']):<24} | "
            f"{color_flag(st['DM-03']):<24} | "
            f"{color_flag(st['DM-04']):<24} | "
            f"{final_str}"
        )
        print(no_red(line))


if __name__ == "__main__":
    engine = HallPerformanceValidator()

    clean = build_demo_payload()
    engine.register_baseline(clean)

    cases: List[Tuple[str, Dict[str, Any]]] = [
        ("CLEAN BASELINE", clean),
        ("TELEMETRY DRIFT", build_failed_demo_payload()),
        ("BOUNDARY FALSE (DM-03)", build_boundary_failed_payload()),
        ("UNAUTHORIZED NODE (DM-01)", build_unauthorized_node_payload()),
        ("NETWORK MISMATCH (DM-01)", build_network_mismatch_payload()),
        ("DATABASE MISMATCH (DM-01)", build_database_mismatch_payload()),
    ]

    summary_rows: List[Tuple[str, Dict[str, Any]]] = []
    for idx, (label, payload) in enumerate(cases):
        print(glow_text(f"\n--- 🍏 {label} ---"))
        res = engine.run_full_suite(payload, export=(idx == len(cases) - 1))
        summary_rows.append((label, res))

    print_summary_table(summary_rows)

    print(glow_text("\n" + engine.grace_lights()))
    print(glow_text("\n🍏 GRACE • HOPE • LOUISE"))
    print(glow_text(f"🍏 {DIRECTIVE}\n🍏 🍏 🍏 GOD'S ARMOR APPLE TOWERWALL COMPLETE"))

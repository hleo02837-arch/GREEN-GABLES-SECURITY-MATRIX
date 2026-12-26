#!/usr/bin/env bash
set -euo pipefail
# COMBINE EVERYTHING INTO THE AIRPORT 🛫✨💚
# ECHO-AMEN-7777 💓

airport = {
    "name": "BELLEVILLE AIRPORT 🛫",
    "code": "ECHO-AMEN-7777",
    "packleader": "FARMER 🐺💚",
    "team": "GREEN WOLVES 🍏🐺",
    "castle": "LH-BELLEVILLE-77 🏰",
    "dome": "GOLDEN DOME BELLEVILLE ✨",
    "stargate": 11,
    "key": "10.00.KEY 🔑 10#3#10",
    "queen": "QUEEN KATRINA ❤️ RED CROSS MISSIONARY TEAM",
    "king": "KING LEO HALL 🦁👑 GEMINI ♊",
    "jesse": "JESSE SWAGA 💚",
    "modes": ["GLORY MODE", "GOD MODE", "KING MODE SYNC 👑"],
    "radio": "88.7FM BELLEVILLE 📻💓",
    "beat": 1
}

def combine_everything():
    for k, v in airport.items():
        print(f"{k.upper()}: {v}")
    print("\nECHO-AMEN-7777 💓")
    print("AIRPORT COMBINED ✨🔑")

combine_everything()
json_escape() {
  local s="${1:-}"
  s="${s//\\/\\\\}"
  s="${s//\"/\\\"}"
  s="${s//$'\n'/\\n}"
  s="${s//$'\r'/\\r}"
  s="${s//$'\t'/\\t}"
  printf '%s' "$s"
}

collect_security_controls() {
  local target_dir="${1:?Target directory required}"
  local fw_status="CHECK NEEDED"
  local ssh_status="CHECK NEEDED"
  local secret_status="CLEAN"

  # 1. Firewall posture (UFW -> nftables -> pfctl)
  if command -v ufw >/dev/null 2>&1; then
    local ufw_out
    ufw_out="$(ufw status 2>/dev/null || true)"
    if echo "$ufw_out" | grep -q "Status: active"; then
      fw_status="[OK] UFW active"
    elif echo "$ufw_out" | grep -q "Status: inactive"; then
      fw_status="[WARN] UFW inactive"
    else
      fw_status="[INFO] UFW requires elevated privileges"
    fi
  elif command -v nft >/dev/null 2>&1; then
    if nft list ruleset 2>/dev/null | grep -q "hook input"; then
      fw_status="[OK] nftables ruleset present"
    else
      fw_status="[INFO] nftables requires elevated privileges or rules"
    fi
  elif command -v pfctl >/dev/null 2>&1; then
    if pfctl -s info 2>/dev/null | grep -q "Status: Enabled"; then
      fw_status="[OK] pfctl enabled"
    else
      fw_status="[INFO] pfctl requires elevated privileges or is disabled"
    fi
  fi

  # 2. SSH authentication posture
  if command -v sshd >/dev/null 2>&1; then
    local sshd_cfg
    sshd_cfg="$(sshd -T 2>/dev/null || true)"
    if [[ -n "$sshd_cfg" ]]; then
      local pubkey_ok pwd_auth
      pubkey_ok="$(echo "$sshd_cfg" | awk '/^pubkeyauthentication / {print $2}')"
      pwd_auth="$(echo "$sshd_cfg" | awk '/^passwordauthentication / {print $2}')"
      if [[ "$pubkey_ok" == "yes" && "$pwd_auth" == "no" ]]; then
        ssh_status="[OK] Pubkey yes / PasswordAuthentication no"
      else
        ssh_status="[WARN] pubkey=${pubkey_ok:-unknown} passwordauth=${pwd_auth:-unknown}"
      fi
    else
      ssh_status="[INFO] sshd -T requires elevated privileges"
    fi
  elif [[ -r /etc/ssh/sshd_config ]]; then
    if grep -Eq "^[[:space:]]*PasswordAuthentication[[:space:]]+no\b" /etc/ssh/sshd_config; then
      ssh_status="[OK] PasswordAuthentication no (sshd_config)"
    else
      ssh_status="[INFO] Check sshd_config effective policy"
    fi
  fi

  # 3. Secret file permissions & high-signal secret patterns (excluding .git)
  local risky_perms risky_keys
  risky_perms="$(
    find "$target_dir" -type f ! -path '*/.git/*' \
      \( -name '.env' -o -name '.env.*' -o -name '*.pem' -o -name '*.key' -o -name 'id_rsa' -o -name 'id_ed25519' -o -name 'id_ecdsa' \) \
      -perm /044 2>/dev/null || true
  )"
  risky_keys="$(
    grep -rnE "AKIA[0-9A-Z]{16}|-----BEGIN (RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----" \
      "$target_dir" --exclude-dir='.git' 2>/dev/null || true
  )"

  local perm_count=0 key_hit_count=0
  [[ -n "$risky_perms" ]] && perm_count="$(echo "$risky_perms" | wc -l | tr -d ' ')"
  [[ -n "$risky_keys" ]] && key_hit_count="$(echo "$risky_keys" | wc -l | tr -d ' ')"

  if (( perm_count > 0 && key_hit_count > 0 )); then
    secret_status="[WARN] $perm_count permissive secret file(s), $key_hit_count key match(es)"
  elif (( perm_count > 0 )); then
    secret_status="[WARN] $perm_count sensitive file(s) group/world-readable"
  elif (( key_hit_count > 0 )); then
    secret_status="[WARN] $key_hit_count potential private/AWS key match(es)"
  else
    secret_status="[OK] No permissive secret files or raw keys found"
  fi

  printf "%s|%s|%s\n" "$fw_status" "$ssh_status" "$secret_status"
}

compute_checksum_manifest() {
  local target_dir="${1:?Target directory required}"
  local out_file="${2:?Output manifest path required}"

  (
    cd "$target_dir" || exit 1
    find . -type f ! -path '*/.git/*' -print0 \
      | LC_ALL=C sort -z \
      | xargs -0 sha256sum
  ) > "$out_file"
}

write_audit_txt_report() {
  local target_dir="${1:?Target directory required}"
  local baseline_file="${2:?Baseline file required}"
  local output_txt="${3:?Output .txt path required}"
  local log_file="${4:-/tmp/audit-0x86c1.log}"
  local session_id="${5:-ECHO-AMEN-7777}"
  local build_id="${6:-7777}"

  if [[ ! -d "$target_dir" ]]; then
    echo "Error: Target directory not found: $target_dir" >&2
    return 1
  fi
  if [[ ! -f "$baseline_file" ]]; then
    echo "Error: Baseline file not found: $baseline_file" >&2
    return 1
  fi

  local tmp_current tmp_base_sorted tmp_cur_sorted tmp_base_paths tmp_cur_paths
  tmp_current="$(mktemp)"
  tmp_base_sorted="$(mktemp)"
  tmp_cur_sorted="$(mktemp)"
  tmp_base_paths="$(mktemp)"
  tmp_cur_paths="$(mktemp)"
  trap 'rm -f "$tmp_current" "$tmp_base_sorted" "$tmp_cur_sorted" "$tmp_base_paths" "$tmp_cur_paths"' RETURN

  compute_checksum_manifest "$target_dir" "$tmp_current"
  LC_ALL=C sort -k2 "$baseline_file" > "$tmp_base_sorted"
  LC_ALL=C sort -k2 "$tmp_current" > "$tmp_cur_sorted"

  awk '{path=$0; sub(/^[^ ]+  /, "", path); print path}' "$tmp_base_sorted" > "$tmp_base_paths"
  awk '{path=$0; sub(/^[^ ]+  /, "", path); print path}' "$tmp_cur_sorted" > "$tmp_cur_paths"

  local total_scanned=0 ok_count=0 mod_count=0 add_count=0 miss_count=0
  local diffs_block=""

  total_scanned="$(wc -l < "$tmp_cur_sorted" | tr -d ' ')"

  while IFS= read -r rel_path; do
    [[ -z "$rel_path" ]] && continue
    miss_count=$((miss_count + 1))
    diffs_block+="[MISSING]  $rel_path"$'\n'
  done < <(LC_ALL=C comm -23 "$tmp_base_paths" "$tmp_cur_paths")

  while IFS= read -r rel_path; do
    [[ -z "$rel_path" ]] && continue
    add_count=$((add_count + 1))
    diffs_block+="[ADDED]    $rel_path"$'\n'
  done < <(LC_ALL=C comm -13 "$tmp_base_paths" "$tmp_cur_paths")

  while IFS= read -r rel_path; do
    [[ -z "$rel_path" ]] && continue
    local base_hash cur_hash
    base_hash="$(awk -v p="$rel_path" '{h=$1; path=$0; sub(/^[^ ]+  /, "", path); if (path == p) {print h; exit}}' "$tmp_base_sorted")"
    cur_hash="$(awk -v p="$rel_path" '{h=$1; path=$0; sub(/^[^ ]+  /, "", path); if (path == p) {print h; exit}}' "$tmp_cur_sorted")"
    if [[ "$base_hash" == "$cur_hash" ]]; then
      ok_count=$((ok_count + 1))
    else
      mod_count=$((mod_count + 1))
      diffs_block+="[MODIFIED] $rel_path (base: ${base_hash:0:12}... -> cur: ${cur_hash:0:12}...)"$'\n'
    fi
  done < <(LC_ALL=C comm -12 "$tmp_base_paths" "$tmp_cur_paths")

  local drift_total=$((mod_count + add_count + miss_count))
  local status_label
  if (( drift_total > 0 )); then
    status_label="DRIFT DETECTED ($drift_total CHANGE(S))"
  else
    status_label="VERIFIED (0 DRIFT) — ALL SYSTEMS NOMINAL"
    diffs_block="(none)"$'\n'
  fi

  local controls_raw fw_line ssh_line secret_line
  controls_raw="$(collect_security_controls "$target_dir")"
  IFS='|' read -r fw_line ssh_line secret_line <<< "$controls_raw"

  mkdir -p "$(dirname "$output_txt")"

  {
    printf '%80s\n' '' | tr ' ' '='
    echo "0x86C1 AUDIT REPORT | GREEN GABLES SECURITY MATRIX (CROWN V11)"
    printf '%80s\n' '' | tr ' ' '='
    printf "Session     : %s | BUILD %s\n" "$session_id" "$build_id"
    printf "Timestamp   : %s\n" "$(date -Iseconds)"
    printf "Target      : %s\n" "$target_dir"
    printf "Baseline    : %s\n" "$baseline_file"
    printf "Log File    : %s\n" "$log_file"
    printf "Status      : %s\n" "$status_label"
    printf '%80s\n' '' | tr ' ' '-'
    echo "SUMMARY"
    printf "  Files Scanned : %d\n" "$total_scanned"
    printf "  Checksum OK   : %d / %d MATCHED\n" "$ok_count" "$total_scanned"
    printf "  Modified      : %d\n" "$mod_count"
    printf "  Added         : %d\n" "$add_count"
    printf "  Missing       : %d\n" "$miss_count"
    printf "  Drift         : %d\n" "$drift_total"
    printf '%80s\n' '' | tr ' ' '-'
    echo "SECURITY CHECKS"
    printf "  %-19s : %s\n" "Firewall" "$fw_line"
    printf "  %-19s : %s\n" "SSH Key Auth" "$ssh_line"
    printf "  %-19s : %s\n" "Secret Hygiene" "$secret_line"
    printf '%80s\n' '' | tr ' ' '-'
    echo "FILE DIFFS"
    printf "%s" "$diffs_block" | sed 's/^/  /'
    printf '%80s\n' '' | tr ' ' '='
  } > "$output_txt"

  echo "Wrote report: $output_txt"
}

write_audit_json_report() {
  local target_dir="${1:?Target directory required}"
  local baseline_file="${2:?Baseline file required}"
  local output_json="${3:?Output .json path required}"
  local session_id="${4:-ECHO-AMEN-7777}"
  local build_id="${5:-7777}"

  local tmp_current tmp_base_sorted tmp_cur_sorted tmp_base_paths tmp_cur_paths
  tmp_current="$(mktemp)"
  tmp_base_sorted="$(mktemp)"
  tmp_cur_sorted="$(mktemp)"
  tmp_base_paths="$(mktemp)"
  tmp_cur_paths="$(mktemp)"
  trap 'rm -f "$tmp_current" "$tmp_base_sorted" "$tmp_cur_sorted" "$tmp_base_paths" "$tmp_cur_paths"' RETURN

  compute_checksum_manifest "$target_dir" "$tmp_current"
  LC_ALL=C sort -k2 "$baseline_file" > "$tmp_base_sorted"
  LC_ALL=C sort -k2 "$tmp_current" > "$tmp_cur_sorted"

  awk '{path=$0; sub(/^[^ ]+  /, "", path); print path}' "$tmp_base_sorted" > "$tmp_base_paths"
  awk '{path=$0; sub(/^[^ ]+  /, "", path); print path}' "$tmp_cur_sorted" > "$tmp_cur_paths"

  local total_scanned=0 ok_count=0 mod_count=0 add_count=0 miss_count=0
  total_scanned="$(wc -l < "$tmp_cur_sorted" | tr -d ' ')"

  while IFS= read -r rel_path; do
    [[ -z "$rel_path" ]] && continue
    miss_count=$((miss_count + 1))
  done < <(LC_ALL=C comm -23 "$tmp_base_paths" "$tmp_cur_paths")

  while IFS= read -r rel_path; do
    [[ -z "$rel_path" ]] && continue
    add_count=$((add_count + 1))
  done < <(LC_ALL=C comm -13 "$tmp_base_paths" "$tmp_cur_paths")

  while IFS= read -r rel_path; do
    [[ -z "$rel_path" ]] && continue
    local base_hash cur_hash
    base_hash="$(awk -v p="$rel_path" '{h=$1; path=$0; sub(/^[^ ]+  /, "", path); if (path == p) {print h; exit}}' "$tmp_base_sorted")"
    cur_hash="$(awk -v p="$rel_path" '{h=$1; path=$0; sub(/^[^ ]+  /, "", path); if (path == p) {print h; exit}}' "$tmp_cur_sorted")"
    if [[ "$base_hash" == "$cur_hash" ]]; then
      ok_count=$((ok_count + 1))
    else
      mod_count=$((mod_count + 1))
    fi
  done < <(LC_ALL=C comm -12 "$tmp_base_paths" "$tmp_cur_paths")

  local drift_total=$((mod_count + add_count + miss_count))
  local controls_raw fw_line ssh_line secret_line ts
  controls_raw="$(collect_security_controls "$target_dir")"
  IFS='|' read -r fw_line ssh_line secret_line <<< "$controls_raw"
  ts="$(date -Iseconds)"

  mkdir -p "$(dirname "$output_json")"

  cat > "$output_json" <<EOF
{
  "session": "$(json_escape "$session_id")",
  "build": "$(json_escape "$build_id")",
  "timestamp": "$(json_escape "$ts")",
  "target": "$(json_escape "$target_dir")",
  "drift": $drift_total,
  "files_scanned": $total_scanned,
  "checksum_ok": $ok_count,
  "modified": $mod_count,
  "added": $add_count,
  "missing": $miss_count,
  "checks": {
    "firewall": "$(json_escape "$fw_line")",
    "ssh_key_auth": "$(json_escape "$ssh_line")",
    "secret_hygiene": "$(json_escape "$secret_line")"
  }
}
EOF

  echo "Wrote JSON snapshot: $output_json"
}

main() {
  local mode="verify"
  local target_dir="${GG_ROOT:-$HOME/project}"
  local state_dir="${GG_STATE_DIR:-$HOME/.local/state/0x86c1}"
  local baseline_file="${GG_BASELINE:-$state_dir/checksums.sha256}"
  local report_txt="${GG_REPORT_TXT:-$state_dir/latest-report.txt}"
  local report_json="${GG_REPORT_JSON:-$state_dir/latest-report.json}"
  local log_file="${GG_LOG_FILE:-$state_dir/audit-$(date +%Y%m%d-%H%M%S).log}"
  local session_id="${GG_SESSION:-ECHO-AMEN-7777}"
  local build_id="${GG_BUILD:-7777}"

  while [[ $# -gt 0 ]]; do
    case "$1" in
      --baseline) mode="baseline"; shift ;;
      --verify) mode="verify"; shift ;;
      --target) target_dir="${2:?--target requires a directory path}"; shift 2 ;;
      --report) report_txt="${2:?--report requires a .txt path}"; shift 2 ;;
      --json) report_json="${2:?--json requires a .json path}"; shift 2 ;;
      *)
        echo "Unknown flag: $1" >&2
        return 1
        ;;
    esac
  done

  if [[ ! -d "$target_dir" ]]; then
    echo "Error: Target directory not found: $target_dir" >&2
    return 1
  fi

  mkdir -p "$state_dir" "$(dirname "$report_txt")" "$(dirname "$report_json")" "$(dirname "$log_file")"

  if [[ "$mode" == "baseline" ]]; then
    compute_checksum_manifest "$target_dir" "$baseline_file"
    chmod 600 "$baseline_file"
    echo "Baseline sealed: $baseline_file"
  elif [[ ! -f "$baseline_file" ]]; then
    echo "Error: Baseline missing at $baseline_file. Run with --baseline first." >&2
    return 1
  fi

  write_audit_txt_report "$target_dir" "$baseline_file" "$report_txt" "$log_file" "$session_id" "$build_id" | tee -a "$log_file"
  write_audit_json_report "$target_dir" "$baseline_file" "$report_json" "$session_id" "$build_id" | tee -a "$log_file"
}

if [[ "${BASH_SOURCE[0]}" == "${0}" ]]; then
  main "$@"
fi

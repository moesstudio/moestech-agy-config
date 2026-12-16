#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "$0")" && pwd)"
AGY_CONFIG="$HOME/.gemini/config"

usage() {
  cat <<EOF
Usage: ./sync.sh <command> [commit-message]

Commands:
  export          Copy ~/.gemini/config/skills & voice profiles into this repo (no git push)
  push [msg]      Export + git add + git commit + git push (if remote origin exists)
  pull            git pull (if remote origin exists) + install skills & profiles into ~/.gemini/config
  auto [--hook]   Sync once per day (skips immediately if already synced today; --hook emits JSON {})
  install-hook    Register the daily SessionStart hook in ~/.gemini/config/hooks.json
EOF
}

do_export() {
  mkdir -p "$REPO_DIR/skills" "$REPO_DIR/profiles/youtube" "$REPO_DIR/profiles/instagram"

  if [ -d "$AGY_CONFIG/skills" ]; then
    rsync -a --delete \
      --exclude='.DS_Store' \
      --exclude='__pycache__' \
      --exclude='*.pyc' \
      --exclude='.datacloud_skills_manifest' \
      "$AGY_CONFIG/skills/" "$REPO_DIR/skills/"
  fi

  for sub in youtube instagram; do
    if [ -d "$AGY_CONFIG/$sub" ]; then
      rsync -a \
        --include='*.md' \
        --exclude='*' \
        "$AGY_CONFIG/$sub/" "$REPO_DIR/profiles/$sub/"
    fi
  done

  echo "Exported skills & voice profiles into $REPO_DIR"
}

do_install() {
  mkdir -p "$AGY_CONFIG/skills" "$AGY_CONFIG/youtube" "$AGY_CONFIG/instagram"

  if [ -d "$REPO_DIR/skills" ]; then
    rsync -a \
      --exclude='.DS_Store' \
      --exclude='__pycache__' \
      --exclude='*.pyc' \
      "$REPO_DIR/skills/" "$AGY_CONFIG/skills/"
  fi

  for sub in youtube instagram; do
    if [ -d "$REPO_DIR/profiles/$sub" ]; then
      rsync -a \
        --include='*.md' \
        --exclude='*' \
        "$REPO_DIR/profiles/$sub/" "$AGY_CONFIG/$sub/"
    fi
  done

  echo "Installed skills & voice profiles into $AGY_CONFIG (mcp_config.json untouched)"
}

CMD="${1:-}"
case "$CMD" in
  export)
    do_export
    ;;
  push)
    do_export
    cd "$REPO_DIR"
    git add -A
    if git diff --cached --quiet; then
      echo "No changes to commit."
    else
      MSG="${2:-Sync Antigravity skills and profiles}"
      git commit -m "$MSG"
    fi
    if git remote get-url origin >/dev/null 2>&1; then
      git push -u origin HEAD
    else
      echo "No git remote 'origin' configured yet. Add a private repo remote and run: git push -u origin main"
    fi
    ;;
  pull|install)
    cd "$REPO_DIR"
    if [ "$CMD" = "pull" ] && git remote get-url origin >/dev/null 2>&1; then
      git pull --rebase
    fi
    do_install
    ;;
  auto)
    HOOK_MODE="${2:-}"
    STAMP_FILE="$AGY_CONFIG/.last_agy_sync_date"
    TODAY="$(date +%Y-%m-%d)"

    # Fast-path: already synced today -> exit immediately
    if [ -f "$STAMP_FILE" ] && [ "$(cat "$STAMP_FILE" 2>/dev/null || true)" = "$TODAY" ]; then
      if [ "$HOOK_MODE" = "--hook" ]; then
        printf '{}\n'
      else
        echo "Already synced today ($TODAY)."
      fi
      exit 0
    fi

    cd "$REPO_DIR"
    if [ "$HOOK_MODE" = "--hook" ]; then
      # Silent fail-open sync so offline/network errors never block session startup
      if git remote get-url origin >/dev/null 2>&1; then
        git pull --rebase --autostash >/dev/null 2>&1 || true
      fi
      do_install >/dev/null 2>&1 || true
      mkdir -p "$AGY_CONFIG"
      printf '%s\n' "$TODAY" > "$STAMP_FILE"
      printf '{}\n'
    else
      if git remote get-url origin >/dev/null 2>&1; then
        git pull --rebase --autostash || true
      fi
      do_install
      mkdir -p "$AGY_CONFIG"
      printf '%s\n' "$TODAY" > "$STAMP_FILE"
    fi
    ;;
  install-hook)
    mkdir -p "$AGY_CONFIG"
    HOOKS_FILE="$AGY_CONFIG/hooks.json"
    HOOK_CMD="$REPO_DIR/sync.sh auto --hook"
    python3 - "$HOOKS_FILE" "$HOOK_CMD" <<'PY'
import json, os, sys

hooks_file, hook_cmd = sys.argv[1], sys.argv[2]
data = {}
if os.path.exists(hooks_file):
    with open(hooks_file, "r", encoding="utf-8") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError:
            data = {}

hooks = data.setdefault("hooks", {})
session_start = hooks.setdefault("SessionStart", [])

# Remove any previous daily-skill-sync entry pointing to sync.sh
session_start = [
    h for h in session_start
    if not (isinstance(h, dict) and "sync.sh auto --hook" in str(h.get("command", "")))
]
session_start.append({
    "type": "command",
    "command": hook_cmd,
    "timeout": 15
})
hooks["SessionStart"] = session_start

with open(hooks_file, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)
    f.write("\n")

print(f"Registered SessionStart daily auto-sync hook in {hooks_file}")
PY
    ;;
  *)
    usage
    exit 1
    ;;
esac

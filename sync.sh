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
  *)
    usage
    exit 1
    ;;
esac

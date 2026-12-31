#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LOCAL=0
FORCE=0

usage() {
  cat <<'EOF'
Usage: ./scripts/install-claude-commands.sh [--local] [--force]

  --local   Install to ./.claude/commands instead of ~/.claude/commands
  --force   Overwrite commands that already exist with the same name
EOF
}

while [ "$#" -gt 0 ]; do
  case "$1" in
    --local) LOCAL=1 ;;
    --force) FORCE=1 ;;
    -h|--help) usage; exit 0 ;;
    *)
      echo "Unknown option: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
  shift
done

if [ "$LOCAL" -eq 1 ]; then
  DEST="$ROOT/.claude/commands"
else
  DEST="${CLAUDE_COMMANDS_DIR:-$HOME/.claude/commands}"
fi

mkdir -p "$DEST"

skipped=0
for source in "$ROOT"/skills/*.md; do
  [ -f "$source" ] || continue
  name="$(basename "$source")"
  if [ -e "$DEST/$name" ] && [ "$FORCE" -ne 1 ]; then
    echo "Skipped $name: $DEST/$name already exists (use --force to overwrite)" >&2
    skipped=$((skipped + 1))
    continue
  fi
  cp "$source" "$DEST/$name"
done

chmod +x "$ROOT"/tools/*.py "$ROOT"/tools/*.sh 2>/dev/null || true

echo "Installed Claude Code commands to $DEST"
if [ "$skipped" -gt 0 ]; then
  echo "Preserved $skipped existing command(s); use --force to overwrite."
fi

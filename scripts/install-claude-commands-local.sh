#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DEST="${CLAUDE_LOCAL_COMMANDS_DIR:-$ROOT/.claude/commands}"

mkdir -p "$DEST"
cp "$ROOT"/skills/*.md "$DEST"/
chmod +x "$ROOT"/tools/*.py "$ROOT"/tools/*.sh 2>/dev/null || true

echo "Installed Claude Code commands to $DEST (repo-local)"

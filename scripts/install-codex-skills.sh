#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LOCAL=0
FORCE=0

usage() {
  cat <<'EOF'
Usage: ./scripts/install-codex-skills.sh [--local] [--force]

  --local   Install to ./.agents/skills instead of ~/.codex/skills
  --force   Overwrite skills that already exist with the same name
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
  DEST="$ROOT/.agents/skills"
else
  DEST="${CODEX_HOME:-$HOME/.codex}/skills"
fi

python3 "$ROOT/scripts/sync-codex-skills.py"
mkdir -p "$DEST"

skipped=0
for skill_dir in "$ROOT"/codex-skills/*; do
  [ -d "$skill_dir" ] || continue
  name="$(basename "$skill_dir")"
  if [ -e "$DEST/$name" ]; then
    if [ "$FORCE" -ne 1 ]; then
      echo "Skipped $name: $DEST/$name already exists (use --force to overwrite)" >&2
      skipped=$((skipped + 1))
      continue
    fi
    rm -rf "$DEST/$name"
  fi
  cp -R "$skill_dir" "$DEST/$name"
done

chmod +x "$ROOT"/tools/*.py "$ROOT"/tools/*.sh 2>/dev/null || true

echo "Installed Codex skills to $DEST"
if [ "$skipped" -gt 0 ]; then
  echo "Preserved $skipped existing skill(s); use --force to overwrite."
fi
echo "Run ./scripts/install-codex-prompts.sh if you want slash-command prompts."
echo "Restart Codex to pick up new skills."

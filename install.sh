#!/bin/sh
# Install all skills in this repository into an Agent Skills directory.
# Usage:
#   ./install.sh --hermes
#   ./install.sh --claude
#   ./install.sh --codex
#   ./install.sh --cursor
#   ./install.sh --target /path/to/skills [--copy] [--force] [--dry-run]

set -eu

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd -P)
SKILLS_SRC="$SCRIPT_DIR/skills"
TARGET_DIR=""
MODE="symlink"
FORCE=0
DRY_RUN=0

usage() {
  cat <<'EOF'
Usage: ./install.sh [OPTIONS]

Targets (pick one):
  --hermes          Install to ${HERMES_HOME:-$HOME/.hermes}/skills
  --claude          Install to $HOME/.claude/skills
  --codex           Install to $HOME/.agents/skills (use --target ~/.codex/skills for legacy Codex)
  --cursor          Install to $HOME/.cursor/skills
  --target DIR      Install to a custom skills directory

Options:
  --copy            Copy skill folders instead of symlinking
  --force           Overwrite existing non-managed skill directories or files
  --dry-run         Print actions without modifying files
  -h, --help        Show this help message
EOF
}

resolve_existing_dir() {
  CDPATH= cd -- "$1" 2>/dev/null && pwd -P
}

resolve_target_canonical() {
  _t="$1"
  if [ -d "$_t" ]; then
    resolve_existing_dir "$_t"
    return
  fi
  if command -v realpath >/dev/null 2>&1; then
    _r=$(realpath -m -- "$_t" 2>/dev/null || true)
    if [ -n "$_r" ]; then
      printf '%s\n' "$_r"
      return 0
    fi
  fi
  if command -v python3 >/dev/null 2>&1; then
    python3 -c 'import os, sys; print(os.path.realpath(sys.argv[1]))' "$_t"
    return
  fi
  # Pure-POSIX fallback: refuse '..' in non-existing suffix so parent aliasing cannot bypass checks.
  case "/$_t/" in
    */../*)
      echo "error: refusing '..' in non-existent target path '$_t'" >&2
      return 1
      ;;
  esac
  _parent=$(dirname -- "$_t")
  _base=$(basename -- "$_t")
  while [ ! -d "$_parent" ] && [ "$_parent" != "/" ] && [ "$_parent" != "." ]; do
    _base="$(basename -- "$_parent")/$_base"
    _parent=$(dirname -- "$_parent")
  done
  _p_real=$(resolve_existing_dir "$_parent") || return 1
  if [ "$_p_real" = "/" ]; then
    printf '/%s\n' "$_base"
  else
    printf '%s/%s\n' "$_p_real" "$_base"
  fi
}

while [ "$#" -gt 0 ]; do
  case "$1" in
    --hermes)
      TARGET_DIR="${HERMES_HOME:-$HOME/.hermes}/skills"
      shift
      ;;
    --claude)
      TARGET_DIR="$HOME/.claude/skills"
      shift
      ;;
    --codex)
      TARGET_DIR="$HOME/.agents/skills"
      shift
      ;;
    --cursor)
      TARGET_DIR="$HOME/.cursor/skills"
      shift
      ;;
    --target)
      if [ "$#" -lt 2 ]; then
        echo "error: --target requires a directory argument" >&2
        exit 1
      fi
      TARGET_DIR="$2"
      shift 2
      ;;
    --copy)
      MODE="copy"
      shift
      ;;
    --force)
      FORCE=1
      shift
      ;;
    --dry-run)
      DRY_RUN=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "error: unknown argument: $1" >&2
      usage >&2
      exit 1
      ;;
  esac
done

if [ -z "$TARGET_DIR" ]; then
  echo "error: specify a target (--hermes, --claude, --codex, --cursor, or --target DIR)" >&2
  usage >&2
  exit 1
fi

TARGET_REAL=$(resolve_target_canonical "$TARGET_DIR") || {
  echo "error: cannot resolve target path: $TARGET_DIR" >&2
  exit 1
}

case "$TARGET_REAL" in
  "$SKILLS_SRC"|"$SKILLS_SRC"/*)
    echo "error: target '$TARGET_DIR' resolves inside source directory '$SKILLS_SRC'; refusing to overwrite source skills" >&2
    exit 1
    ;;
esac

if [ -e "$TARGET_DIR" ] && [ ! -d "$TARGET_DIR" ]; then
  echo "error: target exists and is not a directory: $TARGET_DIR" >&2
  exit 1
fi

# Preflight every destination before modifying anything so failures are atomic.
for skill_dir in "$SKILLS_SRC"/*; do
  [ -d "$skill_dir" ] || continue
  [ -f "$skill_dir/SKILL.md" ] || continue
  skill_name=$(basename "$skill_dir")
  dest="$TARGET_REAL/$skill_name"
  src_real=$(resolve_existing_dir "$skill_dir")

  if [ -e "$dest" ] || [ -L "$dest" ]; then
    if [ -L "$dest" ]; then
      link_target=$(readlink "$dest" 2>/dev/null || true)
      dest_real=$(resolve_existing_dir "$dest" 2>/dev/null || true)
      if [ "$dest_real" = "$src_real" ] || [ "$link_target" = "$skill_dir" ]; then
        continue
      fi
      if [ "$FORCE" -ne 1 ]; then
        echo "error: existing symlink '$dest' points elsewhere ('$link_target'); re-run with --force to replace" >&2
        exit 1
      fi
    else
      dest_real=$(resolve_existing_dir "$dest" 2>/dev/null || true)
      if [ "$dest_real" = "$src_real" ]; then
        echo "error: destination '$dest' aliases source '$src_real'; refusing to delete source" >&2
        exit 1
      fi
      if [ "$FORCE" -ne 1 ]; then
        echo "error: existing path '$dest' already exists; re-run with --force to overwrite" >&2
        exit 1
      fi
    fi
  fi
done

if [ "$DRY_RUN" -eq 0 ]; then
  mkdir -p "$TARGET_REAL"
  TARGET_REAL=$(resolve_existing_dir "$TARGET_REAL") || {
    echo "error: cannot resolve created target directory: $TARGET_DIR" >&2
    exit 1
  }
  case "$TARGET_REAL" in
    "$SKILLS_SRC"|"$SKILLS_SRC"/*)
      echo "error: target '$TARGET_DIR' resolves inside source directory '$SKILLS_SRC'; refusing to overwrite source skills" >&2
      exit 1
      ;;
  esac
fi

INSTALLED=0
for skill_dir in "$SKILLS_SRC"/*; do
  [ -d "$skill_dir" ] || continue
  [ -f "$skill_dir/SKILL.md" ] || continue
  skill_name=$(basename "$skill_dir")
  dest="$TARGET_REAL/$skill_name"

  if [ "$DRY_RUN" -eq 1 ]; then
    echo "[dry-run] $MODE: $skill_dir -> $dest"
    INSTALLED=$((INSTALLED + 1))
    continue
  fi

  if [ -L "$dest" ]; then
    rm -f "$dest"
  elif [ -e "$dest" ]; then
    rm -rf "$dest"
  fi

  if [ "$MODE" = "copy" ]; then
    cp -R "$skill_dir" "$dest"
  else
    ln -s "$skill_dir" "$dest"
  fi
  echo "installed ($MODE): $skill_name -> $dest"
  INSTALLED=$((INSTALLED + 1))
done

echo "Done: $INSTALLED skill(s) ready in $TARGET_REAL"

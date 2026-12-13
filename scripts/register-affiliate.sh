#!/bin/sh
# Run from the branch checkout in Cloud setup, before starting a new chat.
set -eu
cd "$(dirname "$0")/.."
root=$(pwd -P)
name=${1:-affiliate-video-production}
src="$root/.agents/skills/$name"
dest="$HOME/.agents/skills/$name"
test -f "$src/SKILL.md"
if [ -e "$dest" ] || [ -L "$dest" ]; then
  if [ "$(readlink -f "$dest")" != "$src" ]; then
    echo "Existing skill at $dest points elsewhere. Nothing overwritten." >&2
    exit 1
  fi
else
  mkdir -p "$HOME/.agents/skills"
  ln -s "$src" "$dest"
fi
printf 'Skill: %s -> %s\n' "$dest" "$src"

#!/bin/sh
# Run from the branch checkout in Cloud setup, before starting a new chat.
set -eu
cd "$(dirname "$0")"
root=$(pwd -P)
name=affiliate-video-production
src="$root/.agents/skills/$name"
dest="$HOME/.agents/skills/$name"
test -f "$src/SKILL.md"
mkdir -p "$HOME/.agents/skills"
if [ -e "$dest" ] || [ -L "$dest" ]; then
  if [ "$(readlink -f "$dest")" != "$src" ]; then
    echo "Existing skill at $dest points elsewhere. Nothing overwritten." >&2
    exit 1
  fi
else
  ln -s "$src" "$dest"
fi
printf 'Skill: %s -> %s\n' "$dest" "$src"
./setup.sh --install-only

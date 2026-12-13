#!/bin/bash
# Run in the selected branch checkout with the same HOME as the Cloud agent.
set -euo pipefail
cd "$(dirname "$0")/.."
bash studio/setup.sh
test "$(readlink -f "$HOME/.agents/skills/talking-head-studio")" = "$PWD/.agents/skills/talking-head-studio"
.studio-env/bin/python studio/test_guards.py
.studio-env/bin/python studio/test_editor.py

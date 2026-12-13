#!/bin/sh
set -eu
cd "$(dirname "$0")"
exec ./setup.sh --install-only

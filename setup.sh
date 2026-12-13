#!/bin/sh
set -eu
cd "$(dirname "$0")"
for tool in node npm chromium ffmpeg ffprobe; do command -v "$tool" || exit 1; done
mkdir -p input output public/products public/footage public/fonts public/audio
if [ ! -x node_modules/.bin/remotion ] || ! sha256sum -c node_modules/.engine-lock >/dev/null 2>&1; then
 npm ci --no-fund --no-audit
 sha256sum package-lock.json >node_modules/.engine-lock
fi
if [ -d .git ]; then git archive HEAD --format=zip -o engine.zip; fi
exec npm start

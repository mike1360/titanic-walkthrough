#!/bin/sh
set -eu
cd "$(dirname "$0")"
case "${1:-pull}" in
  pull) exec python3 tools/assets.py ;;
  *) echo "Usage: ./assets.sh pull" >&2; exit 2 ;;
esac

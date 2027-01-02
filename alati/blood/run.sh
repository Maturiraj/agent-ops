#!/usr/bin/env bash
set -euo pipefail
if [[ $# -eq 0 ]]; then set -- .; fi
original="$(realpath "${1:?Navedite korijen izvornog repozitorija}")/alati/stanje_rada.py"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
cd "$(dirname "$0")"
blood check
blood lint
blood build --release -o "$tmp/port-test"
PORT_BIN="$tmp/port-test" python3 check.py "$original"

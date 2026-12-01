#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
if [[ $(id -u) == 0 ]]; then
    echo "Run this script as your Mac user. Sudo, if needed, is requested on praksa." >&2
    exit 1
fi
cd "$(dirname "$0")"
base=/home/lblaskovic/rs/rs3
release=$(ssh praksa "umask 077 && mkdir -p '$base/releases' && mktemp -d '$base/releases/kamere.XXXXXXXX'")
[[ "$release" == "$base"/releases/kamere.* ]]
files=(Dockerfile .dockerignore compose.yaml start-praksa.sh configure-rs3-proxy.sh requirements.txt *.py middleware/*.py models/*.py routers/*.py)
COPYFILE_DISABLE=1 tar --format=ustar -cf - "${files[@]}" | ssh praksa "tar -xf - -C '$release'"

# On first deployment, stage a consistent SQLite backup together with its signing key.
if [[ -f .local/studenti.sqlite3 ]] && ssh praksa "test ! -e '$base/kamere-data'"; then
    stage=$(mktemp -d)
    trap 'rm -rf "$stage"' EXIT
    cp .local/jwt.key "$stage/jwt.key"
    python3 - "$stage/studenti.sqlite3" <<'PY'
import sqlite3
import sys
from contextlib import closing

with closing(sqlite3.connect("file:.local/studenti.sqlite3?mode=ro", uri=True)) as src:
    with closing(sqlite3.connect(sys.argv[1])) as dest:
        src.backup(dest)
PY
    COPYFILE_DISABLE=1 tar --format=ustar -C "$stage" -cf - jwt.key studenti.sqlite3 |
        ssh praksa "umask 077 && mkdir '$release/seed' && tar -xf - -C '$release/seed'"
fi

ssh -t praksa "cd '$release' && bash ./start-praksa.sh '$base'"
ssh -t praksa "cd '$release' && sudo bash ./configure-rs3-proxy.sh"
schema=$(curl -fsS --max-time 15 https://fipubot.unipu.hr/rs3/openapi.json)
python3 -c 'import json, sys; assert "/kamere/{kamera_id}/ocitanje" in json.load(sys.stdin)["paths"]' <<< "$schema"
printf '\nSwagger: https://fipubot.unipu.hr/rs3/docs\n'

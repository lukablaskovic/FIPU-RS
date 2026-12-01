#!/usr/bin/env bash
set -euo pipefail

host=fipubot.unipu.hr
conf=/home/ntankovic/praksa/nginx.conf
network=rs3-ingress
# Verify the actual served certificate and chain for this hostname.
curl -sS --max-time 10 --resolve "$host:443:127.0.0.1" "https://$host/" -o /dev/null
actual=$(docker inspect nginx --format '{{range .Mounts}}{{if eq .Destination "/etc/nginx/conf.d/default.conf"}}{{.Source}}{{end}}{{end}}')
[[ "$actual" == "$conf" ]] || { echo "Unexpected nginx config mount: $actual" >&2; exit 1; }
docker exec nginx nginx -t
docker network inspect "$network" >/dev/null 2>&1 || docker network create "$network"
for container in rs3-kamere-api-1 nginx; do
    if ! docker network inspect "$network" --format '{{range .Containers}}{{println .Name}}{{end}}' | grep -Fxq "$container"; then
        docker network connect "$network" "$container"
    fi
done

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
candidate=$work/candidate
mounted=/etc/nginx/conf.d/default.conf
docker exec nginx cat "$mounted" > "$work/mounted"
python3 - "$conf" "$candidate" "$work/mounted" <<'PY'
import re
import sys
from pathlib import Path
conf, candidate, mounted = map(Path, sys.argv[1:])
source = conf.read_text()
rule = """
    # RS3 camera API
    location ^~ /rs3/ {
        resolver 127.0.0.11 valid=10s;
        set $rs3_backend rs3-kamere-api-1:8000;
        rewrite ^/rs3/(.*)$ /$1 break;
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_pass http://$rs3_backend;
    }
"""
if rule not in source:
    if "/rs3/" in source:
        sys.exit("An RS3 route already exists. Inspect it before editing.")
    pattern = r"(?m)^([ \t]*listen[ \t]+443[ \t]+ssl;[ \t]*\n[ \t]*server_name[ \t]+fipubot\.unipu\.hr;[ \t]*$)"
    source, count = re.subn(pattern, lambda m: m[0] + "\n" + rule, source)
    if count != 1:
        sys.exit("Could not uniquely identify the fipubot TLS block. Config untouched.")
live = mounted.read_text()
if live != conf.read_text() and live != source and live != source.replace("\n" + rule, "", 1):
    sys.exit("Host and container configs differ beyond RS3. Inspect before reloading.")
candidate.write_text(source)
PY
if ! cmp -s "$conf" "$candidate"; then
    backup=$(mktemp "${conf}.before-rs3.XXXXXXXX")
    cat "$conf" > "$backup"
    echo "Backup: $backup"
    cat "$candidate" > "$conf"
fi
# A single-file bind mount can still point at an older inode.
if ! docker exec nginx cat "$mounted" | cmp -s - "$candidate"; then
    docker exec -i nginx sh -c 'cat > "$1"' sh "$mounted" < "$candidate"
fi
if ! docker exec nginx nginx -t || ! docker exec nginx nginx -s reload; then
    if [[ -n ${backup:-} ]]; then cat "$backup" > "$conf"; fi
    if ! docker exec nginx cat "$mounted" | cmp -s - "$work/mounted"; then
        docker exec -i nginx sh -c 'cat > "$1"' sh "$mounted" < "$work/mounted"
    fi
    exit 1
fi
schema=$(curl -fsS --retry 5 --retry-all-errors --retry-delay 1 --resolve "$host:443:127.0.0.1" "https://$host/rs3/openapi.json")
python3 -c 'import json,sys; assert "/kamere/{kamera_id}/ocitanje" in json.load(sys.stdin)["paths"]' <<< "$schema"

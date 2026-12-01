#!/usr/bin/env bash
set -euo pipefail
base=$1

umask 077
exec 9>"$base/.kamere-deploy.lock"
flock 9
export RS3_DATA_DIR="$base/kamere-data"
if [[ -d seed && ! -e "$RS3_DATA_DIR" ]]; then
    mv seed "$RS3_DATA_DIR"
fi
rm -rf ./seed
mkdir -p "$RS3_DATA_DIR"
# Compose also reads these values when sudo clears the shell environment.
printf 'RS3_UID=%s\nRS3_GID=%s\nRS3_DATA_DIR=%s\n' "$(id -u)" "$(id -g)" "$RS3_DATA_DIR" > .env
docker_cmd=(docker)
if ! docker info >/dev/null 2>&1; then docker_cmd=(sudo docker); fi
"${docker_cmd[@]}" compose -p rs3-kamere up --build -d --wait api
curl --fail --silent --show-error http://127.0.0.1:18003/health

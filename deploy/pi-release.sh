#!/usr/bin/env bash
set -euo pipefail

revision=${1:?Pass the Git commit SHA}
[[ $revision =~ ^[0-9a-f]{40}$ ]]
export SHEKEL_STATE_DIR=${SHEKEL_STATE_DIR:-/srv/shekel}
export SHEKEL_CONFIG="$SHEKEL_STATE_DIR/tracker.env"
export SHEKEL_IMAGE="shekel-tracker:$revision"
test -r "$SHEKEL_CONFIG"
release_file="$SHEKEL_STATE_DIR/active-image"
compose=(docker compose --project-name shekel-tracker)
previous=""

exec 9>"$SHEKEL_STATE_DIR/release.lock"
flock 9
if [[ -f $release_file ]]; then
    read -r previous < "$release_file"
    [[ $previous =~ ^shekel-tracker:[0-9a-f]{40}$ ]]
fi
"${compose[@]}" build --pull tracker
if [[ -n $("${compose[@]}" ps --status running -q tracker) ]]; then
    backup="/backups/predeploy-$(date -u +%Y%m%dT%H%M%SZ)-${revision:0:12}.sqlite3"
    "${compose[@]}" exec -T tracker flask --app shekel backup "$backup"
fi

if "${compose[@]}" up -d --no-build --wait --wait-timeout 75; then
    printf '%s\n' "$SHEKEL_IMAGE" > "$release_file.new"
    mv "$release_file.new" "$release_file"
else
    if [[ -n $previous && $previous != "$SHEKEL_IMAGE" ]]; then
        echo "Release failed its health check. Restoring $previous." >&2
        SHEKEL_IMAGE="$previous" "${compose[@]}" up -d --no-build --wait --wait-timeout 75
    fi
    exit 1
fi

#!/usr/bin/env bash
set -euo pipefail

revision=${1:?Pass the Git commit SHA}
[[ $revision =~ ^[0-9a-f]{40}$ ]]
if [[ -n ${SHEKEL_STATE_DIR:-} || -r /srv/shekel/tracker.env ]]; then
    state_dir=${SHEKEL_STATE_DIR:-/srv/shekel}
    default_config="$state_dir/tracker.env"
    export SHEKEL_DATA_VOLUME="${SHEKEL_DATA_VOLUME:-$state_dir/data}"
    export SHEKEL_BACKUP_VOLUME="${SHEKEL_BACKUP_VOLUME:-$state_dir/backups}"
else
    state_dir="$HOME/apps/Shekel-Tracker"
    if [[ ! -r $state_dir/.env && -r $HOME/Shekel-Tracker/.env ]]; then
        state_dir="$HOME/Shekel-Tracker"
    fi
    default_config="$state_dir/.env"
fi
export SHEKEL_CONFIG="${SHEKEL_CONFIG:-$default_config}"
export SHEKEL_IMAGE="shekel-tracker:$revision"
if [[ ! -r $SHEKEL_CONFIG ]]; then
    printf 'Deployment environment file is missing or unreadable: %s\n' "$SHEKEL_CONFIG" >&2
    exit 1
fi
release_file="$state_dir/active-image"
compose=(docker compose --env-file "$SHEKEL_CONFIG" --project-name shekel-tracker)
previous=""

exec 9>"$state_dir/release.lock"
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

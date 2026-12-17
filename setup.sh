#!/usr/bin/env bash
set -e
cd "$(dirname "$(realpath "$0")")"
./install.sh
exec ./run.sh "$@"

#!/bin/sh
# Offline verification from a writable unpacked copy.
set -eu
cd "$(dirname "$0")"

if [ "$#" -gt 1 ]; then exit 2; fi
case "${1:-}" in
    ""|--checksums|--forward|--maximum) ;;
    *) printf '%s\n' 'Usage: /bin/sh verify.sh [--checksums | --maximum | --forward]' >&2; exit 2 ;;
esac
shasum -a 256 -c SHA256SUMS
if [ "${1:-}" = "--checksums" ]; then
    (cd certificate && shasum -a 256 -c proof.sha256)
    printf '%s\n' 'Package and proof checksums passed. No proof computations were run.'
    exit 0
fi
if [ "${1:-}" = "--maximum" ]; then
    cd certificate
    python3 -I verify_rigidity.py
    python3 -I verify_geometry.py
    directory=$(mktemp -d "$PWD/maximum.XXXXXXXX")
    trap 'rm -f "$directory/verify_neighborhood"; rmdir "$directory"' EXIT
    "${CXX:-c++}" -O3 -std=c++20 -Wall -Wextra -pedantic verify_neighborhood.cpp -o "$directory/verify_neighborhood"
    "$directory/verify_neighborhood"
    printf '%s\n' 'Maximum-size classification checks passed. General covering was skipped.'
    exit 0
fi
/bin/sh certificate/replay.sh "$@"
python3 -I independent_checks.py
printf '%s\n' 'All Paley double checks passed.'

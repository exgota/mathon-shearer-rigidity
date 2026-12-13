#!/bin/sh
# Recheck frozen premises and certificates without trusting any SAT result.
set -eu
cd "$(dirname "$0")"
export TMPDIR="$PWD"
directory=$(mktemp -d "$PWD/recheck.XXXXXXXX")
cleanup_replay_directory() {
    rm -f "$directory/enumerate_rigidity" "$directory/verify_neighborhood" "$directory/check_neighborhood" "$directory/verify_coverage" "$directory/check_counts" "$directory/check_coverage"
    rmdir "$directory"
}
trap cleanup_replay_directory EXIT
shasum -a 256 -c proof.sha256
python3 -I verify_anchor.py
python3 -I verify_rigidity.py
python3 -I verify_geometry.py
for program in enumerate_rigidity verify_neighborhood check_neighborhood check_counts verify_coverage
do
    "${CXX:-c++}" -std=c++20 -O3 -Wall -Wextra -pedantic "$program.cpp" -o "$directory/$program"
done
"$directory/enumerate_rigidity"
"$directory/verify_neighborhood"
"$directory/check_neighborhood" 20 21
"$directory/check_counts"
"$directory/verify_coverage" 11 64 1
if [ "${1:-}" = "--forward" ]; then
    "${CXX:-c++}" -std=c++20 -O3 -Wall -Wextra -pedantic check_coverage.cpp -o "$directory/check_coverage"
    "$directory/check_coverage" 11 64
fi
printf '%s\n' 'Certificate checks passed.'

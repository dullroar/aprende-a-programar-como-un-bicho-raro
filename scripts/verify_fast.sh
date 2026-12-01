#!/usr/bin/env bash
# Run the fast check of the edition.
#
# Run me when: I changed a file and want the fast check of the edition.
#
# It runs "python3 -I tools/verify.py --fast" and passes all arguments on.
# Then it always runs "python3 -I tools/edition_checks.py" (the edition checks E01 to E14).
# Exit code 0 means both pass. Exit code is not 0 if either one fails.
set -uo pipefail
cd "$(dirname "$0")/.."
status=0
python3 -I tools/verify.py --fast "$@" || status=1
python3 -I tools/edition_checks.py || status=1
exit "$status"

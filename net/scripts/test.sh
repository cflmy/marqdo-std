#!/bin/sh
# Explicit inputs only: a verified CLI binary and a Bundle that installs this
# component's modules at their frozen paths. Never discovers sibling checkouts.
set -eu
: "${MARQDO_BIN:?set MARQDO_BIN to the verified marqdo executable}"
: "${MARQDO_STDLIB_DIR:?set MARQDO_STDLIB_DIR to the installed Bundle}"
python3 "$(dirname "$0")/run_cases.py" "$@"
if [ "$#" -eq 0 ]; then
  python3 "$(dirname "$0")/run_loopback.py"
fi

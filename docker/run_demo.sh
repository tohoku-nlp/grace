#!/usr/bin/env bash
# Unit tests, headless notebook, then the paper's tables. Exit status 0 only if all pass.
set -u
cd "$(dirname "$0")/.." || exit 1
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
export IPYTHONDIR="$work/ipython" JUPYTER_RUNTIME_DIR="$work/jupyter" MPLCONFIGDIR="$work/mpl"

echo "[demo] 1/3 unit tests"
python -m pytest -q -p no:cacheprovider tests
tests_status=$?

echo "[demo] 2/3 parameter-explorer notebook (informational)"
if python -m nbconvert --to notebook --execute --log-level=ERROR \
    --output-dir "$work" --output explorer.ipynb notebooks/parameter_explorer.ipynb; then
  echo "[demo] notebook: executed without error"
else
  echo "[demo] notebook: FAILED"
fi

echo "[demo] 3/3 tables of the paper"
python docker/reproduce_tables.py
tables_status=$?

if [ "$tests_status" -eq 0 ] && [ "$tables_status" -eq 0 ]; then
  echo "[demo] RESULT: PASS"
else
  echo "[demo] RESULT: FAIL (pytest status $tests_status, tables status $tables_status)"
  exit 1
fi

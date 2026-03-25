#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export PYTHONPATH="$SCRIPT_DIR:$PYTHONPATH"
export AIRFLOW__CORE__DAGS_FOLDER="$SCRIPT_DIR/dags"
export AIRFLOW__CORE__LOAD_EXAMPLES=False

cd "$SCRIPT_DIR"
source .venv/bin/activate 2>/dev/null || true
airflow webserver --port 8081

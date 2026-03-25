#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
AIRFLOW_HOME="${AIRFLOW_HOME:-$HOME/airflow}"
CFG="$AIRFLOW_HOME/airflow.cfg"

if [ ! -f "$CFG" ]; then
  echo "Run 'airflow db migrate' first (with AIRFLOW_HOME=$AIRFLOW_HOME)"
  exit 1
fi

DAGS_PATH="$SCRIPT_DIR/dags"
sed -i.bak "s|^dags_folder = .*|dags_folder = $DAGS_PATH|" "$CFG"
sed -i.bak 's/^load_examples = .*/load_examples = False/' "$CFG"
echo "Updated $CFG: dags_folder=$DAGS_PATH, load_examples=False"
echo "Restart webserver and scheduler."

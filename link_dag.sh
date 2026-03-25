#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
AIRFLOW_DAGS="${AIRFLOW_HOME:-$HOME/airflow}/dags"
mkdir -p "$AIRFLOW_DAGS"
ln -sf "$SCRIPT_DIR/dags/etl_pipeline_dag.py" "$AIRFLOW_DAGS/etl_pipeline_dag.py"
echo "Linked to $AIRFLOW_DAGS"
ls -la "$AIRFLOW_DAGS/etl_pipeline_dag.py"

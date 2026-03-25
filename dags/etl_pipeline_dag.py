from pathlib import Path
import sys

PROJECT_ROOT = str(Path(__file__).resolve().parent.parent)
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime


def _run(module_path: str):
    def _():
        sys.path.insert(0, PROJECT_ROOT)
        mod = __import__(module_path, fromlist=["run"])
        mod.run()
    return _


with DAG(
    dag_id="etl_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
) as dag:
    ingest_products = PythonOperator(
        task_id="ingest_products",
        python_callable=_run("pipelines.ingestion.products"),
    )
    ingest_orders = PythonOperator(
        task_id="ingest_orders",
        python_callable=_run("pipelines.ingestion.orders"),
    )
    ingest_events = PythonOperator(
        task_id="ingest_events",
        python_callable=_run("pipelines.ingestion.events"),
    )
    clean = PythonOperator(
        task_id="clean",
        python_callable=_run("pipelines.transform.clean"),
    )
    join = PythonOperator(
        task_id="join",
        python_callable=_run("pipelines.transform.join"),
    )
    aggregate = PythonOperator(
        task_id="aggregate",
        python_callable=_run("pipelines.transform.aggregate"),
    )
    fact_sales = PythonOperator(
        task_id="fact_sales",
        python_callable=_run("pipelines.mart.fact_sales"),
    )
    dim_product = PythonOperator(
        task_id="dim_product",
        python_callable=_run("pipelines.mart.dim_product"),
    )

    [ingest_products, ingest_orders, ingest_events] >> clean >> join >> [aggregate, fact_sales, dim_product]

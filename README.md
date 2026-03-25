# E-commerce analytics ETL pipeline

End-to-end **ETL** for sample e-commerce data: ingest orders (API), products (CSV), and clickstream (JSONL), then clean, join, aggregate, and load **star-schema** marts (fact sales, dim product). Orchestrated with **Apache Airflow** (`dag_id`: `etl_pipeline`) or runnable as a **single Python script** without Airflow.

**Stack:** Python 3.11+, `uv`, Pandas, PyArrow, HTTPX, Airflow 2.10.x (see `pyproject.toml`).

## Repository (GitHub)

| Field | Suggestion |
|-------|------------|
| **Name** | `ecommerce-analytics-etl-airflow` or `ecommerce-etl-pipeline` |
| **Description** | Apache Airflow + Pandas ETL: ingest e-commerce data, transform to Parquet, build fact/dim marts. DAG `etl_pipeline` or `uv run python run_pipeline.py`. |

**Short description (≤350 chars):**  
`Pandas/PyArrow ETL for e-commerce: orders, products, events → clean → join → aggregates → star-schema marts. Apache Airflow DAG etl_pipeline or local run_pipeline.py. uv + Python 3.11+.`

## Project layout

```
ecommerce-analytics-pipeline/
├── dags/
│   └── etl_pipeline_dag.py   # Airflow DAG: ingestion → transform → mart tasks
├── pipelines/
│   ├── ingestion/
│   │   ├── orders.py         # orders API
│   │   ├── products.py       # product CSV
│   │   └── events.py         # clickstream JSONL
│   ├── transform/
│   │   ├── clean.py          # dedup, nulls, types
│   │   ├── join.py           # orders + products
│   │   └── aggregate.py      # daily sales, top products
│   └── mart/
│       ├── fact_sales.py     # fact table
│       └── dim_product.py    # dimension table
├── config/
│   └── settings.py           # paths, env, connection IDs
├── data/
│   ├── raw/                  # landing zone
│   ├── staged/               # cleaned / intermediate
│   └── mart/                 # analytics tables
├── scripts/
│   └── generate_data.py      # optional sample data generation
├── configure_airflow.sh      # point Airflow dags_folder here; disable examples
├── link_dag.sh               # symlink or link DAGs into AIRFLOW_HOME
├── run_airflow.sh            # helper to start webserver
├── run_airflow_scheduler.sh  # helper to start scheduler
├── run_pipeline.py           # run full pipeline without Airflow
├── pyproject.toml
└── uv.lock
```

## Pipeline stages

| Stage | Purpose |
|-------|---------|
| **Raw** | Landing zone; immutable copy of incoming data. |
| **Ingestion** | Validate, fix types, drop bad rows; Parquet for fast reads. |
| **Clean** | Dedupe and standardize before joins and aggregations. |
| **Join** | Attach product attributes to orders. |
| **Aggregate** | Daily and category-level rollups. |
| **Mart** | Fact + dimension tables for BI-style analytics. |

## Run locally (no Airflow)

From the repository root:

```bash
uv sync
uv run python run_pipeline.py
```

## Run with Airflow (Linux / WSL2)

Airflow is easiest on Linux or WSL. Use your clone path instead of the example below.

**First-time setup**

```bash
cd /path/to/ecommerce-analytics-pipeline
uv sync
export AIRFLOW_HOME=~/airflow
airflow db migrate
airflow users create --username admin --password admin --firstname a --lastname b --role Admin --email a@b.com
./configure_airflow.sh
./link_dag.sh
```

`configure_airflow.sh` sets `dags_folder` to this project and turns off example DAGs (run once after `db migrate`).

**Start scheduler and UI** (tasks need the project on `PYTHONPATH`):

```bash
cd /path/to/ecommerce-analytics-pipeline
export PYTHONPATH=$(pwd):$PYTHONPATH
source .venv/bin/activate
airflow webserver --port 8081
```

In another terminal:

```bash
cd /path/to/ecommerce-analytics-pipeline
export PYTHONPATH=$(pwd):$PYTHONPATH
source .venv/bin/activate
airflow scheduler
```

Open [http://localhost:8081](http://localhost:8081), find DAG **`etl_pipeline`**, enable it, then trigger a run. If the DAG is missing, check **Browse → Import Errors**.

**Example path on Windows + WSL:**  
`/mnt/c/Users/<you>/WEB/python/data-modeling/ecommerce-analytics-pipeline`

## License

Add a `LICENSE` file when publishing the repository.

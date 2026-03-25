from pipelines.ingestion.orders import run as ingest_orders
from pipelines.ingestion.products import run as ingest_products
from pipelines.ingestion.events import run as ingest_events
from pipelines.transform.clean import run as clean
from pipelines.transform.join import run as join
from pipelines.transform.aggregate import run as aggregate
from pipelines.mart.fact_sales import run as fact_sales
from pipelines.mart.dim_product import run as dim_product

def main():
    ingest_products()
    ingest_orders()
    ingest_events()
    clean()
    join()
    aggregate()
    fact_sales()
    dim_product()

if __name__ == "__main__":
    main()
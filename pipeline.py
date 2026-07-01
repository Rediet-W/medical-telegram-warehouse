from dagster import op, job, Definitions, ScheduleDefinition

@op
def scrape_telegram_data(context):
    context.log.info("Starting Telegram Scraper...")
    return "raw_data_path"

@op
def run_yolo_enrichment(context, data_path):
    context.log.info("Running YOLO detection...")
    return "processed_data_path"

@op
def run_dbt_transformations(context, processed_path):
    context.log.info("Running dbt models...")
    # Your dbt subprocess logic
    return "transformed_data"

@job
def medical_warehouse_job():
    raw_data = scrape_telegram_data()
    enriched_data = run_yolo_enrichment(raw_data)
    run_dbt_transformations(enriched_data)

# THIS IS THE MISSING PART
defs = Definitions(
    jobs=[medical_warehouse_job],
)
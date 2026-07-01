# Medical Telegram Data Warehouse

## Overview
A robust ELT pipeline that extracts data from public medical Telegram channels, transforms it using dbt, enriches it with YOLO, and exposes it via a FastAPI analytical API.

## Project Architecture
Architecture
Extract: Python scripts pull JSON data from Telegram channels.

Load: Raw data is loaded into PostgreSQL (raw schema).

Transform (dbt): Data is modeled into a Star Schema (dim_channels, dim_dates, fct_messages).

Enrich (YOLOv8): Computer Vision is used to classify image content, creating an enriched fact table (fct_image_detections).

Key Analytical Findings
Performance: product_display images currently drive the highest engagement, averaging 486 views per post compared to 386 for lifestyle and 352 for other content.

Visual Strategy: TikvahPharma is the primary channel being analyzed, demonstrating a clear focus on visual product-heavy marketing.
## Tech Stack
- **Languages:** Python
- **Orchestration:** Dagster (or Python Scripts)
- **Transformation:** dbt (Data Build Tool)
- **Database:** PostgreSQL
- **Object Detection:** YOLOv8
- **API:** FastAPI

## Limitations & Considerations
Model Bias: The use of a pre-trained YOLOv8n model (COCO dataset) means the system is optimized for everyday objects (laptops, bottles) rather than domain-specific medical hardware. This may lead to misclassification of specialized medical equipment.

Scalability: While the current setup works for local image processing, production scaling would require a cloud-based inference service (e.g., AWS SageMaker or GCP Vertex AI).

## How to Run
Load Data: python src/load_to_postgres.py

Object Detection: python src/yolo_detect.py

Build Models: dbt run

Test: dbt test

## Getting Started
1. Clone the repo.
2. Set up a virtual environment: `python -m venv venv && source venv/bin/activate`
3. Install dependencies: `pip install -r requirements.txt`
4. Set up your `.env` file with `TELEGRAM_API_ID`, `HASH`, and Database credentials.

## Project Structure
- `src/`: Scraper scripts and enrichment logic.
- `medical_warehouse/`: dbt project files.
- `api/`: FastAPI application code.
- `data/`: Raw data lake (ignored in git).

## 🚀 Analytical API (Task 4)
We developed a FastAPI-based REST API to expose the enriched data warehouse directly to end-users and analytical dashboards. This allows for real-time querying of our Telegram marketing performance data.

### Features
- **Top Products:** Retrieve the most mentioned products across all channels.
- **Channel Activity:** Track posting frequency and engagement trends per channel.
- **Message Search:** Keyword-based search to identify specific content.
- **Visual Content Stats:** Analyze engagement metrics (`avg_views`) categorized by object detection results (promotional, product_display, etc.).

### How to Run the API
1. Ensure your virtual environment is active.
2. Navigate to the project root and run:
   ```bash
   uvicorn api.main:app --reload

The API documentation is automatically generated via OpenAPI/Swagger. You can test all endpoints directly from the /docs interface in your browser.




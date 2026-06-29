# Medical Telegram Data Warehouse

## Overview
A robust ELT pipeline that extracts data from public medical Telegram channels, transforms it using dbt, enriches it with YOLO, and exposes it via a FastAPI analytical API.

## Project Architecture
[Insert a brief text-based diagram here, or a link to an image]
Raw Data (Telegram) -> Data Lake (JSON) -> PostgreSQL (Warehouse) -> dbt (Transformation) -> API

## Tech Stack
- **Languages:** Python
- **Orchestration:** Dagster (or Python Scripts)
- **Transformation:** dbt (Data Build Tool)
- **Database:** PostgreSQL
- **Object Detection:** YOLOv8
- **API:** FastAPI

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
# Air Quality Monitoring Project

## Overview
This project is an end-to-end data pipeline and analytics dashboard for monitoring air quality across multiple locations. It extracts air quality data from the OpenAQ API, transforms and stores it in a DuckDB database, and provides interactive visualizations through a Dash web application.

## Project Structure

### `pipeline/`
ETL (Extract, Transform, Load) pipeline that manages data ingestion:
- **`extraction.py`**: Fetches air quality data from OpenAQ data archive for specified locations and date ranges
- **`transformation.py`**: Cleans, validates, and transforms raw air quality measurements
- **`database_manager.py`**: Manages database connections and query execution

### `dashboard/`
Interactive web application built with Dash and Plotly:
- **`app.py`**: Dash application with multiple tabs for visualization:
  - **Sensor Locations Tab**: Interactive map showing all monitoring station locations
  - **Parameter Plots Tab**: Time series and distribution analysis for PM10, PM2.5, and SO₂ measurements with customizable location, parameter, and date range filters

### `sql/`
Database schema and queries:
- **`ddl/`**: Data Definition Language - schemas and table structures
- **`dml/`**: Data Manipulation Language - inserts and views for raw and presentation layers

### `notebooks/`
Jupyter notebooks for exploration and analysis:
- **`api-exploration.ipynb`**: Exploring OpenAQ API structure and data availability
- **`data-quality-check.ipynb`**: Validating data integrity and completeness
- **`s3-exploration.ipynb`**: Investigating S3-based data sources

### Configuration Files
- **`locations.json`**: Mapping of OpenAQ location IDs to location names across South Africa
- **`secrets.json`**: API keys and sensitive credentials (git-ignored)
- **`requirements.txt`**: Python dependencies including Dash, DuckDB, Pandas, Plotly, and OpenAQ

## Setup & Usage

### Prerequisites
- Python 3.8+
- Virtual environment (optional but recommended)

### Installation
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Running the Dashboard
```bash
python dashboard/app.py
```
Access the dashboard at `http://127.0.0.1:8050`

### Running the ETL Pipeline
```bash
python3 pipeline/extraction.py \
  --locations_file_path ./locations.json \
  --start_date 2024-01 \
  --end_date 2024-03 \
  --database_path ./air_quality.db \
  --extract_query_template_path ./sql/dml/raw/0_raw_air_quality_insert.sql \
  --source_base_path s3://openaq-data-archive/records/csv.gz
```

## Database
- **Type**: DuckDB (embedded SQL database)
- **File**: `air_quality.db`
- **Key Tables**:
  - `raw.air_quality`: Raw measurement data
  - `presentation.air_quality`: Cleaned measurements for analysis
  - `presentation.latest_param_values_per_location`: Latest readings per location
  - `presentation.daily_air_quality_stats`: Daily aggregated statistics

## Parameters Tracked
- **PM10**: Particulate Matter (≤10 micrometers) in µg/m³
- **PM2.5**: Fine Particulate Matter in µg/m³
- **SO₂**: Sulfur Dioxide in ppb

## Key Features
- Real-time air quality data ingestion from OpenAQ
- Multi-location monitoring across South Africa
- Interactive filtering by location, parameter, and date range
- Temporal analysis (time-series trends)
- Distribution analysis (weekday patterns)
- Geographic visualization of monitoring stations

## To run directly, input the following into the terminal
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install dash plotly duckdb pandas
python dashboard/app.py


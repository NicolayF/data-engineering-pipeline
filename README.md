# 🌦️ Weather Data Pipeline (End-to-End ELT)

This project implements an end-to-end ELT data pipeline that ingests real-time weather data from an external API, loads it into a cloud data warehouse, and transforms it into analytics-ready datasets using dbt.

---

## 🚀 Architecture

API → Python → BigQuery → dbt → Analytics Tables

---

## 🧰 Tech Stack

- Python (data ingestion & automation)
- SQL (data transformations)
- dbt (data modeling & testing)
- BigQuery (cloud data warehouse)
- Git (version control)

---

## 📊 Project Overview

This pipeline extracts weather data for multiple cities using an external API, loads raw data into BigQuery, and applies transformations to create clean and aggregated datasets for analysis.

---

## 🔄 Pipeline Steps

### 1. Data Extraction & Load
- Extracts data from OpenWeather API using Python
- Loads raw data into BigQuery (`raw_weather` table)

### 2. Data Transformation (dbt)
- **Staging Layer (`stg_weather`)**
  - Cleans and standardizes raw data
  - Casts data types and formats timestamps

- **Mart Layer (`weather_summary`)**
  - Aggregates weather metrics by city
  - Calculates average, min, and max temperature

---

## ✅ Data Quality

Implemented data validation using dbt tests:
- `not_null` checks for key fields
- `accepted_values` to enforce valid city names

---

## 📁 Project Structure

```
data-engineering-pipeline/
│
├── src/
│   └── extract_load.py
│
├── weather_pipeline/
│   ├── models/
│   │   ├── staging/
│   │   │   └── stg_weather.sql
│   │   │   └── schema.yml
│   │   └── marts/
│   │       └── weather_summary.sql
│   └── dbt_project.yml
│
├── .env
├── .gitignore
└── README.md
```
---

## ⚙️ Setup

1. Clone the repository
2. Create and activate a virtual environment:
`python3 -m venv venv`
`source venv/bin/activate`
3. Install dependencies:
`pip install -r requirements.txt`
4. Create a `.env` file with your API key:
`OPENWEATHER_API_KEY=your_api_key`
5. Set Google Cloud credentials:
`export GOOGLE_APPLICATION_CREDENTIALS="path/to/key.json"`
6. Run ingestion:
`python3 src/extract_load.py`
7. Run dbt:
`cd weather_pipeline`
`dbt run`
`dbt test`

---

## 🎯 Key Features

- End-to-end ELT pipeline
- Cloud-based data warehouse (BigQuery)
- Modular data transformations with dbt
- Data quality validation with tests
- Scalable and production-oriented structure

---

## 📌 Future Improvements

- Add orchestration (Airflow/Prefect)
- Implement incremental models
- Add more robust data validation tests
- Integrate dashboarding (Power BI / Tableau)

---
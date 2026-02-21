# DataOps ELT Pipeline

## Overview
This project demonstrates an end-to-end ELT pipeline using:
- Apache Airflow for orchestration
- dbt for transformation and testing
- PostgreSQL as data warehouse
- Docker for containerization

## Pipeline Flow
1. Ingest data from CSV (Python)
2. Store in PostgreSQL
3. Transform using dbt
4. Validate using dbt tests
5. Orchestrate via Airflow DAG

## Run Instructions

```bash
docker-compose up --build
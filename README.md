# Customer ETL Pipeline

## Project Overview

A Python-based ETL (Extract, Transform, Load) pipeline built using Microsoft SQL Server.

The project extracts customer records from a SQL Server database, cleans and validates the data, separates rejected records, and loads valid records using incremental loading and UPSERT operations.

It demonstrates practical Data Engineering concepts, including data quality management, incremental extraction, idempotency, transaction handling, logging, and pipeline monitoring.

## Architecture

```text
       SQL Server
           |
           v
    Extract Customers
           |
           v
   Transform & Validate
           |
       +---+---+
       |       |
       v       v
     Valid   Rejected
       |       |
       v       v
   SQL Server  Quarantine
       |
       v
   UPSERT / Load
       |
       v
 Update Watermark
```

## Technologies Used

- Python
- Microsoft SQL Server
- SQL
- PyODBC
- Python Logging
- Environment Variables
- Git and GitHub

## Project Features

- Incremental data extraction using watermarks.
- Data cleaning and standardization.
- Customer record validation.
- Duplicate record detection.
- SQL Server database connectivity using PyODBC.
- INSERT and UPDATE (UPSERT) operations.
- Rejected record quarantine management.
- Duplicate prevention in quarantine records.
- Transaction management with COMMIT and ROLLBACK.
- Environment-based configuration.
- Error handling and logging.
- Execution time monitoring.
- Idempotent ETL execution.

## Database Configuration

**Database:** `DE_Learning`

**SQL Server tables used:**

| Table | Purpose |
|---|---|
| `dbo.PythonCustomers` | Customer source and destination records |
| `dbo.ETL_Watermark` | Stores incremental extraction progress |
| `dbo.RejectedCustomers` | Stores rejected customer records |

## Project Structure

```text
Customer_ETL/
│
├── .env.example
├── .gitignore
├── config.py
├── db_connection.py
├── extract.py
├── transform.py
├── load.py
├── quarantine.py
├── watermark.py
├── main.py
├── test.py
├── README.md
│
└── logs/
    └── etl.log
```

*Note: The actual `.env` file and runtime log files are kept locally and excluded from GitHub.*

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/ManjunathaBhajantri/Customer_ETL.git
```

### 2. Navigate to the project directory

```bash
cd Customer_ETL
```

### 3. Install dependencies

```bash
pip install pyodbc python-dotenv
```

### 4. Configure environment variables

Create a `.env` file using `.env.example` as a reference.

Example:

```env
ETL_ENV=DEVELOPMENT
DB_SERVER=YOUR_SERVER_NAME
DB_DRIVER=ODBC Driver 18 for SQL Server
DB_NAME=DE_Learning
```

Replace the server name with your SQL Server instance.

Never upload your `.env` file or actual credentials to GitHub.

### 5. Database setup

Create the `DE_Learning` database in SQL Server and configure the required source, watermark, and quarantine tables.

Ensure the database connection settings match your local SQL Server environment.

### 6. Run the ETL pipeline

```bash
python main.py
```

## ETL Execution Flow

1. **Watermark Retrieval:** Retrieve the last successful extraction timestamp.
2. **Extraction:** Fetch customer records modified after the watermark.
3. **Transformation:** Clean and standardize customer information.
4. **Validation:** Separate valid and invalid records.
5. **Loading:** Insert new customers and update existing records.
6. **Quarantine:** Store rejected records with rejection reasons.
7. **Watermark Update:** Advance the watermark after successful processing.
8. **Monitoring:** Record execution details, record counts, errors, and execution times.

## Testing and Validation

The pipeline was tested with multiple execution runs.

Observed results during development:

| Metric | Result |
|---|---:|
| Records extracted | 8 |
| Valid records | 4 |
| Rejected records | 4 |
| Records updated | 4 |
| New quarantine records on repeat run | 0 |
| Previously rejected records skipped | 4 |

Repeated execution demonstrated duplicate prevention and idempotent loading.

The pipeline also includes incremental extraction using a stored watermark.

## Data Quality Management

The pipeline validates customer records for:

- Valid customer IDs.
- Non-empty customer names.
- Valid and standardized city names.
- Numeric and non-negative sales amounts.
- Duplicate customer records.

Invalid records are separated and stored in the quarantine table with rejection reasons.

## Future Improvements

- Implement compound watermarks for more reliable incremental extraction.
- Add automated unit and integration testing.
- Improve change detection using record hashes.
- Introduce batch processing for larger datasets.
- Add pipeline alerting and monitoring.
- Integrate workflow orchestration tools.

## Author

**Manjunatha Bhajantri**

Aspiring Data Engineer

GitHub: https://github.com/ManjunathaBhajantri

---

*This project was developed as part of my hands-on Data Engineering learning journey.*

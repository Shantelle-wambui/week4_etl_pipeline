# Week 4 ETL Pipeline

## Project Overview

This project demonstrates a simple ETL (Extract, Transform, Load) pipeline built using Python. The pipeline reads operational sensor data from a CSV file, cleans and validates the data, and then loads it into a SQLite database.

The project also uses Great Expectations for data quality validation, environment variables for configuration management, and logging to keep track of pipeline execution.

---

## Project Structure

```
week4_etl_pipeline/
│
├── data/
│   ├── cleaned_ops.csv
│   └── operational.db
│
├── expectations/
│   └── validate_data.py
│
├── screenshots/
│
├── .env
├── .env.example
├── config.py
├── pipeline.log
├── requirements.txt
├── run_pipeline.py
├── README.md
└──Week4_Technical_Brief_Shantelle_Wambui_Kungu.pdf
```

---

## Technologies Used

- Python 3.11
- Pandas
- SQLAlchemy
- SQLite
- Great Expectations
- python-dotenv

---

## Features

- Extracts data from a CSV file
- Cleans and transforms the data
- Removes duplicate records
- Filters invalid pressure and temperature values
- Validates data using Great Expectations
- Loads cleaned data into a SQLite database
- Records pipeline activities in a log file
- Uses environment variables for configuration
- Implements idempotency by replacing the database table on each run

---

## Installation

1. Clone the repository

```bash
git clone <repository-url>
```

2. Move into the project folder

```bash
cd week4_etl_pipeline
```

3. Create and activate your virtual environment.

4. Install the required packages

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file with the following values:

```text
DATABASE_PATH=data/operational.db
CSV_PATH=data/cleaned_ops.csv

MAX_TEMPERATURE=100
MIN_PRESSURE=0
```

---

## Running the Pipeline

Run the ETL pipeline using:

```bash
python run_pipeline.py
```

The pipeline performs the following steps:

1. Extract data from the CSV file.
2. Transform and clean the dataset.
3. Validate the data using Great Expectations.
4. Load the validated data into SQLite.
5. Record execution details in `pipeline.log`.

---

## Data Validation

The pipeline checks the following rules before loading data into the database:

- Timestamp must not be null.
- Zone must not be null.
- Pressure must be greater than 0.
- Temperature must be below 100°C.
- Flow Rate must be greater than 0.

If validation fails, the pipeline stops and the data is not loaded into the database.

---

## Logging

The pipeline creates a `pipeline.log` file containing:

- Pipeline start time
- Pipeline end time
- Number of extracted rows
- Number of transformed rows
- Validation status
- Number of loaded rows
- Error messages (if any)

---

## Output

After a successful run:

- Cleaned data is loaded into the SQLite database.
- Validation is completed successfully.
- Pipeline execution details are saved in `pipeline.log`.

---
## Technical Brief

The Week 4 Technical Brief is included in this repository.

📄 **[Week4_Technical_Brief_Shantelle_Wambui_Kungu.pdf](Week4_Technical_Brief_Shantelle_Wambui_Kungu.pdf)**

The brief discusses:
- The risks of manual data entry.
- Why automated data pipelines are important.
- The business benefits of automation, including reduced errors, time savings, and faster decision-making.

---


## Author

**Shantelle Wambui Kungu**

PLP Week 4 ETL Pipeline Assignment
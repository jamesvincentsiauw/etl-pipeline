# ETL Pipeline Project
A simple, self-contained Extract-Transform-Load (ETL) pipeline built in Python. This project demonstrates a modular approach to processing CSV data, transforming it, and loading it into SQLite. Designed to be simple to run, yet extendable for more complex pipelines.

# Features
Extract data from CSV (easily extendable to JSON, SQL, etc.)
- Transform data (drop nulls, normalize column names)
- Load data into SQLite database
- Configurable pipeline using YAML
- Simple logging of pipeline progress
- Self-contained project with no external SaaS dependencies

# Project Structure
```
etl-pipeline/
├── pyproject.toml        # Dependency management via uv
├── README.md
├── pipeline.yaml         # Example pipeline configuration
├── data/
│   ├── input.csv         # Input dataset
│   └── output.db         # Output database (generated)
├── etl/
│   ├── __init__.py
│   ├── orchestrator.py
│   ├── extractors.py
│   ├── transformers.py
│   ├── loaders.py
│   └── logger.py
├── run_pipeline.py       # CLI runner
└── tests/                # Unit tests (optional)
```

# Setup
```bash
# install uv if not already
pip install uv

# initialize project environment
uv init etl-pipeline

# add dependencies
uv add pandas sqlalchemy pyyaml
```

# Usage
1. Configure your pipeline in pipeline.yaml:
```bash
extract:
  path: data/input.csv

transform: {}

load:
  db_path: data/output.db
  table: cleaned_data
```
2. Run the pipeline:
```
uv run python run_pipeline.py
```
3. Check results:
- Output SQLite database at data/output.db
- Logs are printed to console

# Sample Input (data/input.csv)
```csv
job_id,title,company,location,type,salary,posted_date,description
1,HVAC Technician,Acme HVAC Ltd,Nelson,Full-time,30-35 NZD/hr,2025-10-01,"Maintain and repair HVAC systems."
2,Painter Foreman,ColorPro Co,Invercargill,Full-time,28-32 NZD/hr,2025-09-28,"Oversee painting jobs and crew."
3,Automotive Mechanic,FastFix Motors,Auckland,Full-time,35-45 NZD/hr,2025-09-30,"Service and repair vehicles to spec."
4,Landscaper,GreenScapes Ltd,Queenstown,Full-time,25-30 NZD/hr,2025-10-02,"Landscape design, planting, maintenance."
5,Security Technician,SafeGuard Security,Christchurch,Full-time,30-35 NZD/hr,2025-09-29,"Install and maintain security systems."
```

# Extending the Project
- Add new extractors for JSON, SQL, or APIs
- Add more transformation functions (filtering, mapping, aggregation)
- Replace SQLite with Postgres for production
- Build a web UI using FastAPI or Streamlit
- Add scheduling for automated pipeline runs
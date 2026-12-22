# Manufacturing Intelligence Dashboard

[![Live Application](https://img.shields.io/badge/Launch-Live%20Dashboard-00C853?style=for-the-badge&logo=streamlit)](https://sergio-manufacturing-intelligence.streamlit.app)

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

## Overview

An interactive manufacturing analytics application developed
to monitor production performance, identify operational
bottlenecks and evaluate manufacturing quality.

This project combines software engineering, database
management and manufacturing operations experience to
support data-driven decision-making.

## Live Application

[Launch Manufacturing Intelligence Dashboard](https://sergio-manufacturing-intelligence.streamlit.app)

## Business Problem

Manufacturing managers need visibility into production
performance, equipment downtime, quality issues and
operational inefficiencies.

This application consolidates manufacturing performance
indicators into an interactive reporting platform.

## Key Features

- Interactive executive dashboard
- Production target monitoring
- Equipment downtime analysis
- Quality yield and defect analysis
- Historical performance trends
- Automated bottleneck identification
- Rule-based operational recommendations
- Dynamic production line filtering
- Interactive reporting periods
- Downloadable CSV reports
- Automated database initialization

## Dataset

| Metric | Simulation |
|---|---:|
| Manufacturing Lines | 4 |
| Historical Days | 90 |
| Initial Production Records | 360 |
| Scheduled Shift Hours | 8 |
| Daily Target Per Line | 1,200 |

All manufacturing data is synthetically generated
for educational and demonstration purposes.

## Technology Stack

| Technology | Application |
|---|---|
| Python | Backend development |
| SQLite | Relational database |
| SQL | Data retrieval and aggregation |
| Pandas | Data manipulation |
| Plotly | Interactive visualization |
| Streamlit | Web application framework |
| CSS | Interface customization |
| Git | Version control |
| GitHub | Source code management |
| Streamlit Community Cloud | Deployment |

## System Architecture

```mermaid
flowchart TD
    A[Manufacturing Data Simulator] --> B[SQLite Database]
    B --> C[SQL Queries]
    C --> D[Pandas Data Processing]
    D --> E[KPI Calculations]
    E --> F[Streamlit Dashboard]
    F --> G[Interactive Visualizations]
    F --> H[Operational Recommendations]
    F --> I[Downloadable Reports]
```

## Key Performance Indicators

### Production Attainment

Actual Production / Production Target × 100

### Defect Rate

Defective Units / Total Units Produced × 100

### Quality Yield

Good Units / Total Units Produced × 100

### Equipment Availability

Operating Time / Scheduled Production Time × 100

### Average Cycle Time

Operating Time in Seconds / Total Units Produced

## Project Structure

| File | Responsibility |
|---|---|
| dashboard.py | Interactive dashboard |
| analytics.py | Manufacturing KPI calculations |
| database.py | Database creation and management |
| generate_data.py | Historical data simulation |
| main.py | Production data processing |
| production.py | Initial manufacturing calculator |
| queries.py | SQL reporting |
| verify_data.py | Dataset verification |
| requirements.txt | Python dependencies |

## Local Installation

### Clone the repository

```bash
git clone https://github.com/sperezhernandez8440-commits/Manufacturing-Intelligence-Dashboard.git
```

### Navigate to the project

```bash
cd Manufacturing-Intelligence-Dashboard
```

### Create a virtual environment

```bash
python3 -m venv .venv
```

### Activate the environment on macOS or Linux

```bash
source .venv/bin/activate
```

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Generate manufacturing data

```bash
python generate_data.py
```

### Launch the application

```bash
python -m streamlit run dashboard.py
```

## Future Development

- Predictive maintenance using machine learning
- Equipment maintenance ticket management
- Automated testing with Pytest
- Continuous integration with GitHub Actions
- Docker containerization
- Advanced production forecasting
- REST API development

## Dashboard Preview

![Manufacturing Dashboard](assets/dashboard-preview.png)

## Author

Sergio Hernandez

Software Engineering | Data Analytics | Manufacturing Operations
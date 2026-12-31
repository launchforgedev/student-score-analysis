# Q2 – Student Score Analysis

## Objective

Fetch student test-score records from a REST API, calculate summary statistics and generate a bar chart.

## Components

- `api.py` – a small Flask REST API that serves sample student records at `/api/students`.
- `analysis.py` – fetches the API response, validates and processes the records, calculates the average/highest/lowest scores, and saves a chart as `student_scores.png`.
- `requirements.txt` – Python dependencies.
- `student_scores.svg` – chart preview of the sample records.

## Technologies

- Python 3
- Flask
- Requests
- Pandas
- Matplotlib

## Setup

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run the application

Start the API in terminal 1:

```bash
python3 api.py
```

Run the analysis in terminal 2:

```bash
source venv/bin/activate
python3 analysis.py
```

The analysis script saves a fresh chart as `student_scores.png` in the current working directory. The committed SVG is a preview of the sample data.

## API endpoint

```
GET http://127.0.0.1:5000/api/students
```

## Assumption

The assignment prompt did not specify a student-score API endpoint. A local Flask API with sample student data is therefore used to demonstrate the complete REST API client, data-processing and visualization workflow. It can be replaced with the required external API URL when one is provided.

## Expected sample-data statistics

For the six sample records in `api.py`:

- Average: 84.17
- Highest score: 95
- Lowest score: 68

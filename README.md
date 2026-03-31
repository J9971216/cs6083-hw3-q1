# CS6083 HW3 Q1 - Flight Search Web Application

A Flask web application for searching flights and viewing seat availability, built on a PostgreSQL database.

## Prerequisites

- Python 3
- PostgreSQL with the `flights` database loaded (schema and data from HW2)

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install flask psycopg2-binary
```

## Run

```bash
source venv/bin/activate
python3 app.py
```

Then open http://127.0.0.1:5001 in your browser.

## Usage

1. Enter origin and destination airport codes (e.g. JFK, LAX) and a date range, then click **Search Flights**.
2. View the list of matching flights with flight number, departure date, origin, destination, departure time, and airline.
3. Click on a flight number to see the plane capacity and number of available seats.

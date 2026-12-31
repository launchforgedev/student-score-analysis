# Q1 – Books API to SQLite

## Objective

Fetch book information from a REST API, store selected fields in a local SQLite database, and display the stored records.

## Implementation outline

1. Send an HTTP GET request to the Open Library Search API.
2. Parse the JSON response.
3. Extract the book title, author and first publication year when available.
4. Create a SQLite table.
5. Insert records using parameterized SQL statements.
6. Query and display the saved books.

## Requirements

- Python 3
- requests

Install the dependency:

```bash
python3 -m pip install requests
```

Run:

```bash
python3 main.py
```

## Assumption

The implementation uses the Open Library Search API as the external books REST API. Some records may not contain author or publication-year metadata, so these fields should be handled as optional values.

## Source

The `main.py` file in this directory contains the implementation.

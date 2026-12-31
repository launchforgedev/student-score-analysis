# Q3 – CSV to SQLite

## Objective

Read user names and email addresses from a CSV file and insert valid records into a local SQLite database.

## Files

- `users.csv` – sample input data.
- `import_users.py` – validates records and imports them into SQLite.
- `users.db` – generated database file (not committed).

## Features

- Reads CSV rows using Python's built-in `csv` module.
- Checks that the required `name` and `email` columns exist.
- Trims whitespace and normalizes email addresses to lowercase.
- Performs basic email-format validation.
- Uses a UNIQUE constraint to avoid duplicate email addresses.
- Uses parameterized SQL statements.
- Commits valid records and rolls back if an unexpected import error occurs.

## Run

```bash
python3 import_users.py
```

## Verify the database

```bash
sqlite3 users.db
```

Then run:

```sql
.tables
SELECT * FROM users;
.quit
```

## Assumption

The input CSV contains a header row with columns named `name` and `email`. The generated database is excluded from version control because it can be recreated by running the script.

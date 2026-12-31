import csv
import re
import sqlite3

CSV_FILE = "users.csv"
DB_FILE = "users.db"


def validate_email(email):
    pattern = r"^[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}$"
    return bool(re.match(pattern, email))


def import_users():
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
        """
    )

    inserted = 0
    skipped = 0

    try:
        with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            if not {"name", "email"}.issubset(reader.fieldnames or []):
                raise ValueError("CSV must contain name and email columns.")

            for row in reader:
                name = (row.get("name") or "").strip()
                email = (row.get("email") or "").strip().lower()

                if not name or not validate_email(email):
                    print(f"Skipping invalid record: {row}")
                    skipped += 1
                    continue

                try:
                    cursor.execute(
                        "INSERT INTO users (name, email) VALUES (?, ?)",
                        (name, email),
                    )
                    inserted += 1
                except sqlite3.IntegrityError:
                    print(f"Skipping duplicate email: {email}")
                    skipped += 1

        connection.commit()
        print("\nImport completed!")
        print(f"Inserted: {inserted}")
        print(f"Skipped: {skipped}")

    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


if __name__ == "__main__":
    import_users()

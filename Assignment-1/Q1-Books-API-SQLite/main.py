import sqlite3
import requests

API_URL = "https://openlibrary.org/search.json"
DB_FILE = "books.db"


def fetch_books(query="python", limit=10):
    """Fetch book records from the Open Library Search API."""
    response = requests.get(
        API_URL,
        params={"q": query, "limit": limit},
        timeout=20,
    )
    response.raise_for_status()
    payload = response.json()

    books = []
    for item in payload.get("docs", []):
        books.append(
            (
                item.get("title") or "Unknown title",
                ", ".join(item.get("author_name", [])) or "Unknown author",
                item.get("first_publish_year"),
            )
        )
    return books


def save_books(books):
    """Create the books table and insert fetched records."""
    with sqlite3.connect(DB_FILE) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT,
                publication_year INTEGER
            )
            """
        )
        connection.executemany(
            """
            INSERT INTO books (title, author, publication_year)
            VALUES (?, ?, ?)
            """,
            books,
        )


def display_books():
    """Read and display the records stored in SQLite."""
    with sqlite3.connect(DB_FILE) as connection:
        rows = connection.execute(
            """
            SELECT id, title, author, publication_year
            FROM books
            ORDER BY id DESC
            LIMIT 10
            """
        ).fetchall()

    print("\nBOOKS STORED IN SQLITE")
    print("----------------------")
    for book_id, title, author, year in rows:
        print(f"{book_id}. {title} | {author} | {year or 'Year unavailable'}")


def main():
    try:
        books = fetch_books()
        if not books:
            print("The API returned no book records.")
            return
        save_books(books)
        display_books()
        print(f"\nSaved {len(books)} book records to {DB_FILE}.")
    except requests.RequestException as error:
        print(f"Unable to fetch books from the API: {error}")
    except sqlite3.Error as error:
        print(f"Database error: {error}")


if __name__ == "__main__":
    main()

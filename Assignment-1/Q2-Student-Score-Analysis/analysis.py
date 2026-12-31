import requests
import pandas as pd
import matplotlib.pyplot as plt


def fetch_student_data():
    url = "http://127.0.0.1:5000/api/students"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        if not isinstance(data, list):
            raise ValueError("Expected the API to return a JSON list.")
        return data
    except (requests.RequestException, ValueError) as error:
        print("API or data error:", error)
        return []


def process_data(data):
    df = pd.DataFrame(data)
    if df.empty or not {"name", "score"}.issubset(df.columns):
        print("No usable student records found.")
        return None

    df["name"] = df["name"].astype("string").str.strip()
    df["score"] = pd.to_numeric(df["score"], errors="coerce")
    df = df.dropna(subset=["name", "score"])
    df = df[df["name"].ne("") & df["score"].between(0, 100)]

    if df.empty:
        print("No valid student scores found.")
        return None

    average = df["score"].mean()
    print("\nSTUDENT SCORE ANALYSIS")
    print("----------------------")
    print(f"Average: {average:.2f}")
    print(f"Highest: {df['score'].max():.2f}")
    print(f"Lowest: {df['score'].min():.2f}")
    print("\nStudent Records:")
    print(df[["name", "score"]].to_string(index=False))
    return df, average


def visualize_data(df, average):
    plt.figure(figsize=(10, 6))
    plt.bar(df["name"], df["score"])
    plt.axhline(
        y=average,
        linestyle="--",
        label=f"Average: {average:.2f}",
    )
    plt.title("Student Performance Analysis")
    plt.xlabel("Student Name")
    plt.ylabel("Score")
    plt.ylim(0, 100)
    plt.legend()
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig("student_scores.png", dpi=300)
    plt.close()
    print("\nChart saved as student_scores.png")


def main():
    data = fetch_student_data()
    if not data:
        return
    result = process_data(data)
    if result is None:
        return
    df, average = result
    visualize_data(df, average)


if __name__ == "__main__":
    main()

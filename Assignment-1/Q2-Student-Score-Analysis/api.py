from flask import Flask, jsonify

app = Flask(__name__)

students = [
    {"id": 1, "name": "Rahul", "score": 85},
    {"id": 2, "name": "Priya", "score": 92},
    {"id": 3, "name": "Arjun", "score": 76},
    {"id": 4, "name": "Sneha", "score": 89},
    {"id": 5, "name": "Kiran", "score": 68},
    {"id": 6, "name": "Ananya", "score": 95},
]


@app.route("/api/students", methods=["GET"])
def get_students():
    return jsonify(students)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)

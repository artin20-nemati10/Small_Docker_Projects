
from flask import Flask, jsonify, request
import os
import time
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)

# Database configuration
DB_CONFIG = {
    "host": os.getenv("DB_HOST", "db"),
    "user": os.getenv("DB_USER", "admin"),
    "password": os.getenv("DB_PASSWORD", "secret"),
    "database": os.getenv("DB_NAME", "cloud_tasks")
}


# Connect to MySQL
def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)


# Initialize database table
def init_db():
    for attempt in range(10):
        try:
            connection = get_db_connection()
            cursor = connection.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS tasks (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    title VARCHAR(255) NOT NULL,
                    completed BOOLEAN DEFAULT FALSE,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            connection.commit()
            cursor.close()
            connection.close()

            print("Database initialized successfully!")
            return

        except Error as error:
            print(f"Database connection attempt {attempt + 1}: {error}")
            time.sleep(3)

    raise RuntimeError("Could not connect to MySQL database")


# Home endpoint
@app.route("/")
def home():
    return jsonify({
        "application": "Cloud Task Manager",
        "status": "running",
        "version": "1.0"
    })


# Get all tasks
@app.route("/tasks", methods=["GET"])
def get_tasks():
    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute("SELECT * FROM tasks ORDER BY id DESC")
        tasks = cursor.fetchall()

        cursor.close()
        connection.close()

        return jsonify(tasks)

    except Error as error:
        return jsonify({"error": str(error)}), 500


# Create a task
@app.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json(silent=True) or {}
    title = data.get("title")

    if not isinstance(title, str) or not title.strip():
        return jsonify({"error": "Valid title is required"}), 400

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            "INSERT INTO tasks (title) VALUES (%s)",
            (title.strip(),)
        )

        connection.commit()
        task_id = cursor.lastrowid

        cursor.close()
        connection.close()

        return jsonify({
            "id": task_id,
            "title": title.strip(),
            "completed": False
        }), 201

    except Error as error:
        return jsonify({"error": str(error)}), 500


# Complete a task
@app.route("/tasks/<int:task_id>/complete", methods=["PUT"])
def complete_task(task_id):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            "UPDATE tasks SET completed = TRUE WHERE id = %s",
            (task_id,)
        )

        connection.commit()
        updated = cursor.rowcount

        cursor.close()
        connection.close()

        if updated == 0:
            return jsonify({"error": "Task not found"}), 404

        return jsonify({
            "message": "Task completed",
            "id": task_id
        })

    except Error as error:
        return jsonify({"error": str(error)}), 500


# Delete a task
@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM tasks WHERE id = %s",
            (task_id,)
        )

        connection.commit()
        deleted = cursor.rowcount

        cursor.close()
        connection.close()

        if deleted == 0:
            return jsonify({"error": "Task not found"}), 404

        return jsonify({"message": "Task deleted"})

    except Error as error:
        return jsonify({"error": str(error)}), 500


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)


from flask import Flask, jsonify
import mysql.connector
import time

app = Flask(__name__)

def get_db_connection():
    for _ in range(10):
        try:
            return mysql.connector.connect(
                host="db",
                user="root",
                password="password",
                database="testdb"
            )
        except Exception as e:
            print(f"MySQL is not ready: {e}")
            time.sleep(2)
    raise Exception("MySQL could not connect after 10 attempts")

@app.route("/users")
def users():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM users;")
    result = [row[0] for row in cursor.fetchall()]
    cursor.close()
    conn.close()
    return jsonify(result)

@app.route("/")
def home():
    return "backend is running"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

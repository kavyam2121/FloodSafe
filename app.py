
from flask import Flask, render_template, request, session, redirect, url_for
import sqlite3

app = Flask(__name__)


# Database connection
def get_db_connection():
    conn = sqlite3.connect("floods.db")
    conn.row_factory = sqlite3.Row
    return conn

# Create database table
def create_table():

    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            mobile TEXT NOT NULL,
            location TEXT NOT NULL,
            emergency TEXT NOT NULL,
            description TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Flood Report Page
@app.route("/report", methods=["GET", "POST"])
def report():

    if request.method == "POST":

        name = request.form["name"]
        mobile = request.form["mobile"]
        location = request.form["location"]
        emergency = request.form["emergency"]
        description = request.form["description"]

        conn = get_db_connection()

        conn.execute("""
            INSERT INTO reports
            (name, mobile, location, emergency, description)
            VALUES (?, ?, ?, ?, ?)
        """, (name, mobile, location, emergency, description))

        conn.commit()
        conn.close()

        message = "Your flood report has been saved successfully!"

        return render_template(
            "report.html",
            message=message
        )

    return render_template("report.html")


# View All Reports
@app.route("/reports")
def reports():

    conn = get_db_connection()

    all_reports = conn.execute(
        "SELECT * FROM reports ORDER BY id ASC"
    ).fetchall()

    conn.close()

    return render_template(
        "reports.html",
        reports=all_reports
    )

# Delete a particular flood report
@app.route("/delete-report/<int:report_id>", methods=["POST"])
def delete_report(report_id):

    conn = get_db_connection()

    conn.execute(
        "DELETE FROM reports WHERE id = ?",
        (report_id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("reports"))

if __name__ == "__main__":

    create_table()

    app.run(debug=True)




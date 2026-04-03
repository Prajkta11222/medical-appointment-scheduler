from flask import Flask, render_template, request, redirect, session, jsonify, Response
import sqlite3
import os
import csv

from database import init_db
from scheduler import Scheduler
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "scheduler_secret_key_2026"
DB = "appointments.db"

init_db()

def get_db_connection():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

# ---------------- VALIDATION ----------------

def validate_doctor_input(name):
    if not name or len(name.strip()) == 0:
        return False, "Doctor name cannot be empty"
    if len(name) > 100:
        return False, "Doctor name too long"
    return True, ""

def validate_patient_input(name):
    if not name or len(name.strip()) == 0:
        return False, "Patient name cannot be empty"
    return True, ""

def validate_slot_input(doctor_id, time):
    if not doctor_id:
        return False, "Select doctor"
    if not time:
        return False, "Time required"
    return True, ""

# ---------------- HOME ----------------

@app.route("/")
def index():
    if 'user' not in session:
        return redirect('/login')

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM doctors")
    doctors_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM patients")
    patients_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM appointments")
    appointments_count = cursor.fetchone()[0]

    cursor.execute("SELECT id, name FROM doctors")
    doctors_list = cursor.fetchall()

    cursor.execute("SELECT id, name FROM doctors")
    all_doctors = cursor.fetchall()

    cursor.execute("SELECT * FROM appointments")
    recent_appointments = cursor.fetchall()

    conn.close()

    return render_template(
        "index.html",
        doctors=doctors_count,
        patients=patients_count,
        appointments=appointments_count,
        doctors_list=doctors_list,
        all_doctors=all_doctors,
        recent_appointments=recent_appointments
    )

# ---------------- ADD DOCTOR ----------------

@app.route("/add_doctor", methods=["POST"])
def add_doctor():
    name = request.form.get("doctor")
    specialty = request.form.get("specialty")

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO doctors(name, specialty) VALUES(?,?)", (name, specialty))
    conn.commit()
    conn.close()

    return redirect("/")

# ---------------- ADD SLOT ----------------

@app.route("/add_slot", methods=["POST"])
def add_slot():
    doctor_id = request.form.get("doctor_id")
    time = request.form.get("time")

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO slots(doctor_id,time) VALUES(?,?)", (doctor_id, time))
    conn.commit()
    conn.close()

    return redirect("/")

# ---------------- ADD PATIENT ----------------

@app.route("/add_patient", methods=["POST"])
def add_patient():
    name = request.form.get("patient")

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO patients(name) VALUES(?)", (name,))
    conn.commit()
    conn.close()

    return redirect("/")

# ---------------- GENERATE ----------------

@app.route("/generate")
def generate():
    if 'user' not in session:
        return redirect('/login')

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM appointments")
    conn.commit()

    scheduler = Scheduler()
    scheduler.run()

    cursor.execute("SELECT COUNT(*) FROM appointments")
    count = cursor.fetchone()[0]

    conn.close()

    if count > 0:
        session['success'] = f"{count} appointments scheduled!"
    else:
        session['error'] = "Scheduling failed"

    return redirect("/")

# ---------------- VIEW ----------------

@app.route("/schedule")
def schedule():
    if 'user' not in session:
        return redirect('/login')

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM appointments")
    data = cursor.fetchall()
    conn.close()

    return render_template("schedule.html", data=data)

# ---------------- LOGIN ----------------

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':

        username = request.form.get('username')
        password = request.form.get('password')

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username=?", (username,))
        user = cursor.fetchone()
        conn.close()

        if user:
            stored_password = user[2]

            # ✅ HASH CHECK
            try:
                if check_password_hash(stored_password, password):
                    session['user'] = username
                    return redirect('/')
            except:
                pass

            # fallback (old users)
            if stored_password == password:
                session['user'] = username
                return redirect('/')

        # demo login
        if username == "admin" and password == "1234":
            session['user'] = username
            return redirect('/')

        return render_template("login.html", error="Invalid credentials")

    return render_template("login.html")

# ---------------- SIGNUP ----------------

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':

        username = request.form.get('username')
        password = request.form.get('password')

        hashed = generate_password_hash(password)

        conn = get_db_connection()
        cursor = conn.cursor()

        try:
            cursor.execute("INSERT INTO users(username,password) VALUES(?,?)", (username, hashed))
            conn.commit()
        except:
            return render_template("signup.html", error="User exists")

        conn.close()

        return redirect('/login')

    return render_template("signup.html")

# ---------------- DOWNLOAD ----------------

@app.route("/download")
def download():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM appointments")
    data = cursor.fetchall()
    conn.close()

    def generate():
        yield "Patient,Doctor,Time,Status\n"
        for row in data:
            status = row['status'] if 'status' in row.keys() else 'Confirmed'
            yield f"{row['patient']},{row['doctor']},{row['time']},{status}\n"

    return Response(generate(), mimetype='text/csv',
                    headers={"Content-Disposition": "attachment;filename=schedule.csv"})

# ---------------- LOGOUT ----------------

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/login')

# ---------------- RUN ----------------

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
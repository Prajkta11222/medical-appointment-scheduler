# 🏥 Intelligent Medical Appointment Scheduler

An AI-based web application that automates medical appointment scheduling using Constraint Satisfaction Problem (CSP) and Backtracking algorithm.

---

## 🚀 Live Demo

👉 Add your deployed link here:
https://medical-appointment-scheduler.onrender.com

---

## 📌 Project Overview

This system helps hospitals and clinics manage appointments efficiently by automatically assigning patients to available doctor time slots while avoiding conflicts.

It replaces manual scheduling with an intelligent, automated solution.

---

## 🎯 Features

### 🔹 Core Features

* Add Doctors with Specialization
* Add Patients
* Define Doctor Time Slots
* Generate Appointment Schedule using AI
* View Scheduled Appointments in Dashboard

### 🔹 Advanced Features

* ✅ Constraint Satisfaction Problem (CSP) based scheduling
* ✅ Backtracking Algorithm implementation
* ✅ Partial Scheduling (assigns maximum possible patients)
* ✅ No Double Booking (conflict-free scheduling)

### 🔹 Extra Enhancements

* 🔐 Secure Login & Signup (Password Hashing)
* 📊 Dashboard with real-time data
* 📁 CSV Export for appointments
* 🏷 Appointment Status (Confirmed)
* ⚙️ Automatic Database Migration
* 🌐 Deployed as live web application

---

## 🧠 AI Concept Used

### Constraint Satisfaction Problem (CSP)

* **Variables:** Patients
* **Domain:** Available doctor time slots
* **Constraints:**

  * No overlapping appointments
  * Each slot used once
  * Only available slots assigned

### Algorithm:

➡ Backtracking Search Algorithm

---

## 🛠 Tech Stack

* **Backend:** Python (Flask)
* **Frontend:** HTML, CSS, JavaScript
* **Database:** SQLite
* **Deployment:** Render
* **AI Logic:** CSP + Backtracking

---

## 📂 Project Structure

```
medical_scheduler_project/
│
├── app.py
├── database.py
├── scheduler.py
├── appointments.db
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── signup.html
│   ├── schedule.html
│
├── static/
│   └── style.css
│
├── requirements.txt
├── Procfile
└── README.md
```

---

## ⚙️ How to Run Locally

```bash
git clone https://github.com/Prajkta11222/medical-appointment-scheduler
cd medical-appointment-scheduler

pip install -r requirements.txt
python app.py
```

👉 Open in browser:
http://127.0.0.1:5000

---

## 📸 Screenshots

* Login Page
* Dashboard
* Add Doctor / Patient / Slots
* Generated Schedule
* CSV Download

(Add images here if needed)

---

## 📈 Future Enhancements

* Priority-based scheduling (emergency cases)
* Email/SMS notifications
* Machine learning for prediction
* Multi-hospital support
* Doctor workload balancing

---

## 👩‍💻 Author

**Prajkta Padare**
📧 [prajktapadare1@gmail.com](mailto:prajktapadare1@gmail.com)

---

## 📚 References

* Artificial Intelligence: A Modern Approach – Russell & Norvig
* Flask Documentation – https://flask.palletsprojects.com/
* Python Documentation – https://www.python.org/

---

## ⭐ Final Note

This project demonstrates how Artificial Intelligence techniques can be applied to solve real-world scheduling problems efficiently in healthcare systems.

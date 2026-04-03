import sqlite3

DB = "appointments.db"

class Scheduler:

    def __init__(self):
        self.used_slots = set()

    def load_data(self):
        conn = sqlite3.connect(DB)
        cursor = conn.cursor()

        cursor.execute("SELECT name FROM patients")
        patients = [row[0] for row in cursor.fetchall()]

        cursor.execute("""
        SELECT d.name, s.time
        FROM doctors d
        JOIN slots s ON d.id = s.doctor_id
        """)
        slots = cursor.fetchall()

        conn.close()
        return patients, slots

    def run(self):
        patients, slots = self.load_data()

        # ❗ validation
        if len(patients) == 0 or len(slots) == 0:
            return False

        conn = sqlite3.connect(DB)
        cursor = conn.cursor()

        assigned = 0

        # ✅ PARTIAL SCHEDULING (IMPORTANT FIX)
        for patient in patients:
            for doctor, time in slots:
                if (doctor, time) not in self.used_slots:

                    cursor.execute("""
                    INSERT INTO appointments(patient,doctor,time)
                    VALUES (?,?,?)
                    """, (patient, doctor, time))

                    self.used_slots.add((doctor, time))
                    assigned += 1
                    break

        conn.commit()
        conn.close()

        return assigned > 0
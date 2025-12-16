import csv
import os

class Doctor:
    def __init__(self, name, specialty):
        self.name = name
        self.specialty = specialty

class Appointment:
    def __init__(self, pid, doctor, date, time):
        self.pid = pid
        self.doctor = doctor
        self.date = date
        self.time = time
        self.token = "APT-" + pid[-3:]

    def save(self):
        file_exists = os.path.exists("appointments.csv")
        f = open("appointments.csv", "a", newline="")
        writer = csv.writer(f)

        # Write header only if file is new
        if not file_exists:
            writer.writerow(["Token", "Date", "Time", "Doctor", "Patient_ID"])

        writer.writerow([self.token, self.date, self.time, self.doctor, self.pid])
        f.close()
        print("Appointment Confirmed! Token:", self.token)

doctors = [
    Doctor("Dr. Sharma", "Cardiologist"),
    Doctor("Dr. Patel", "General")
]

def show_doctors():
    print("\nAvailable Doctors:")
    for i in range(len(doctors)):
        print(i+1, doctors[i].name, "-", doctors[i].specialty)

def is_slot_booked(date, time, doctor):
    if not os.path.exists("appointments.csv"):
        return False

    f = open("appointments.csv", "r")
    reader = csv.reader(f)
    for row in reader:
        if len(row) > 0:
            # Check if Date, Time, and Doctor match
            if row[1] == date and row[2] == time and row[3] == doctor:
                f.close()
                return True
    f.close()
    return False
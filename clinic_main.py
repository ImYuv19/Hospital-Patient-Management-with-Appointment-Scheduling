from patient_class import Patient, search_patient
import scheduler
import pandas as pd
import matplotlib.pyplot as plt

# REQUIREMENT: Decorator
def my_decorator(func):
    def wrapper():
        print("\n========================")
        print(" HOSPITAL CLINIC SYSTEM ")
        print("========================")
        func()
    return wrapper

# Applying the decorator
@my_decorator
def show_menu():
    print("1. Register Patient")
    print("2. Book Appointment")
    print("3. Show Appointments (Pandas + Lambda)")
    print("4. Show Doctor Load Chart")
    print("5. Exit")

while True:
    show_menu()
    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Name: ")
        age = input("Age: ")
        phone = input("Phone: ")
        history = input("Medical History: ")
        p = Patient(name, age, phone, history)
        p.save()
        print("Registered! ID:", p.patient_id)

    elif choice == "2":
        scheduler.show_doctors()
        d = int(input("Select Doctor: ")) - 1
        doctor = scheduler.doctors[d].name

        date = input("Date (YYYY-MM-DD): ")
        time = input("Time (HH:MM): ")

        if scheduler.is_slot_booked(date, time, doctor):
            print("Slot already booked!")
        else:
            pid = input("Enter Patient ID: ")
            if search_patient(pid):
                a = scheduler.Appointment(pid, doctor, date, time)
                a.save()
            else:
                print("Patient ID not found.")

    elif choice == "3":
        try:
            df = pd.read_csv("appointments.csv")
            
            # REQUIREMENT: Use Lambda to sort by Time
            # We convert to a list, sort it, and print it
            data_list = df.values.tolist()
            data_list.sort(key=lambda x: x[2]) # x[2] is the Time column
            
            print("\nSorted Appointments:")
            for row in data_list:
                print(row)
                
        except FileNotFoundError:
            print("No appointments found")

    elif choice == "4":
        try:
            df = pd.read_csv("appointments.csv")
            count = df["Doctor"].value_counts()
            plt.bar(count.index, count.values)
            plt.title("Doctor Appointment Load")
            plt.show()
        except FileNotFoundError:
            print("No data to show")

    elif choice == "5":
        print("Exiting...")
        break
import os

class Patient:
    def __init__(self, name, age, phone, history):
        self.name = name
        self.age = age
        self.phone = phone
        self.history = history
        self.patient_id = "P" + phone[-4:]   # Simple ID using last 4 digits of phone

    def save(self):
        # "a" means append (add to end of file)
        f = open("patients.txt", "a")
        f.write(self.patient_id + "," + self.name + "," + str(self.age) + "," + self.phone + "," + self.history + "\n")
        f.close()

def search_patient(pid):
    if not os.path.exists("patients.txt"):
        return False

    f = open("patients.txt", "r")
    for line in f:
        # Check first item (ID) in the line
        if line.split(",")[0] == pid:
            f.close()
            return True
    f.close()
    return False
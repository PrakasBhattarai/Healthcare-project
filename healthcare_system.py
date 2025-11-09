# Medication class
class Medication:
    def __init__(self, name, dosage, time):
        self.name = name
        self.dosage = dosage
        self.time = time

# Patient class
class Patient:
    def __init__(self, name, age, condition):
        self.name = name
        self.age = age
        self.condition = condition
        self.medications = []

    def add_medication(self, med):
        self.medications.append(med)

# HealthCareSystem class
class HealthCareSystem:
    def __init__(self):
        self.patients = []

    def add_patient(self, patient):
        self.patients.append(patient)

    def view_patients(self):
        if not self.patients:
            print("\nNo patients found.\n")
            return
        print("\n=== Patient List ===")
        for p in self.patients:
            print(f"\nPatient: {p.name}, Age: {p.age}, Condition: {p.condition}")
            if p.medications:
                for m in p.medications:
                    print(f"  - {m.name} ({m.dosage}) at {m.time}")
            else:
                print("No medications assigned.")
        print("\n-------------------")

    def check_due_medications(self, current_time):
        print(f"\nMedications due at {current_time}:\n-------------------------------")
        found = False
        for p in self.patients:
            for m in p.medications:
                if m.time == current_time:
                    print(f"{p.name} needs to take {m.name} ({m.dosage})")
                    found = True
        if not found:
            print("No medications due at this time.\n")

# Load patients from text file
def load_from_file():
    patients = []
    try:
        with open("patients.txt", "r") as file:
            lines = file.readlines()
            current_patient = None
            for line in lines:
                line = line.rstrip()
                if not line:
                    current_patient = None
                    continue
                if not line.startswith("  "):
                    parts = line.split(",")
                    if len(parts) >= 3:
                        current_patient = Patient(parts[0], parts[1], parts[2])
                        patients.append(current_patient)
                elif line.startswith("  ") and current_patient:
                    parts = line.strip().split(",")
                    if len(parts) >= 3:
                        med = Medication(parts[0], parts[1], parts[2])
                        current_patient.add_medication(med)
    except FileNotFoundError:
        print("patients.txt not found. Starting with empty list.")
    return patients

# Save patients to text file
def save_to_file(patients):
    with open("patients.txt", "w") as file:
        for p in patients:
            file.write(f"{p.name},{p.age},{p.condition}\n")
            for m in p.medications:
                file.write(f"  {m.name},{m.dosage},{m.time}\n")
            file.write("\n")
    print("\nData saved successfully!\n")

# Main program
system = HealthCareSystem()
system.patients = load_from_file()

while True:
    print("\n=== Health Care Medication Reminder ===")
    print("1. View All Patients")
    print("2. Add New Patient")
    print("3. Check Due Medications")
    print("4. Save & Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        system.view_patients()
    elif choice == "2":
        name = input("Enter patient name: ")
        age = input("Enter age: ")
        condition = input("Enter condition: ")
        patient = Patient(name, age, condition)

        while True:
            med_name = input("Enter medication name: ")
            dosage = input("Enter dosage (e.g., 500mg): ")
            time = input("Enter time (HH:MM): ")
            patient.add_medication(Medication(med_name, dosage, time))
            more = input("Add another medication? (y/n): ")
            if more.lower() != "y":
                break

        system.add_patient(patient)
        print(f"\nPatient {name} added successfully!\n")
    elif choice == "3":
        current_time = input("Enter current time (HH:MM): ")
        system.check_due_medications(current_time)
    elif choice == "4":
        save_to_file(system.patients)
        print("Exiting program... Stay healthy!")
        break
    else:
        print("Invalid choice. Enter 1-4.")

# Data Structure to store appointments
doctors_schedule = {
    "Dr. A": {"10am": [], "11am": [], "12pm": [], "2pm": [], "3pm": []},
    "Dr. B": {"10am": [], "11am": [], "12pm": [], "2pm": [], "3pm": []},
    "Dr. C": {"10am": [], "11am": [], "12pm": [], "2pm": [], "3pm": []}
}

while True:
    print("\n====== Clinic Appointment System ======")
    print("1. Book Appointment")
    print("2. View Appointment")
    print("3. Cancel Appointment")
    print("4. Show Doctor Availability")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == '1':
        print("\n--- Book Appointment ---")
        name = input("Enter Patient Name: ")
        age = input("Enter Age: ")
        mobile = input("Enter Mobile Number: ")

        print("\nAvailable Doctors:")
        for doc in doctors_schedule:
            print(doc)
        doctor = input("Enter Preferred Doctor Name: ")

        if doctor not in doctors_schedule:
            print("Invalid Doctor Name.")
            continue

        print("\nAvailable Time Slots:")
        time_slots = ["10am", "11am", "12pm", "2pm", "3pm"]
        for slot in time_slots:
            print(slot)

        time_slot = input("Enter Preferred Time Slot: ")

        if time_slot not in doctors_schedule[doctor]:
            print("Invalid Time Slot.")
            continue

        if len(doctors_schedule[doctor][time_slot]) < 3:
            appointment = {
                "name": name,
                "age": age,
                "mobile": mobile
            }
            doctors_schedule[doctor][time_slot].append(appointment)
            print(f"Appointment confirmed with {doctor} at {time_slot}.")
        else:
            print("Sorry, this time slot is full. Please choose another slot.")

    elif choice == '2':
        print("\n--- View Appointment ---")
        mobile = input("Enter your Mobile Number: ")
        found = False
        for doctor in doctors_schedule:
            for time_slot in doctors_schedule[doctor]:
                for appointment in doctors_schedule[doctor][time_slot]:
                    if appointment['mobile'] == mobile:
                        print("\nAppointment Details:")
                        print(f"Patient Name: {appointment['name']}")
                        print(f"Age: {appointment['age']}")
                        print(f"Doctor: {doctor}")
                        print(f"Time Slot: {time_slot}")
                        print(f"Mobile Number: {appointment['mobile']}")
                        found = True
        if not found:
            print("No appointment found with this mobile number.")

    elif choice == '3':
        print("\n--- Cancel Appointment ---")
        mobile = input("Enter your Mobile Number: ")
        found = False
        for doctor in doctors_schedule:
            for time_slot in doctors_schedule[doctor]:
                for appointment in doctors_schedule[doctor][time_slot]:
                    if appointment['mobile'] == mobile:
                        doctors_schedule[doctor][time_slot].remove(appointment)
                        print("Appointment cancelled successfully.")
                        found = True
                        break
                if found:
                    break
            if found:
                break
        if not found:
            print("No appointment found to cancel with this mobile number.")

    elif choice == '4':
        print("\n--- Doctor Availability ---")
        for doctor in doctors_schedule:
            print(f"\nDoctor: {doctor}")
            for time_slot in doctors_schedule[doctor]:
                count = len(doctors_schedule[doctor][time_slot])
                print(f"  {time_slot}: {count}/3 appointments booked.")

    elif choice == '5':
        print("Exiting... Thank you!")
        break

    else:
        print("Invalid choice. Please try again.")

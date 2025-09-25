# Data structures
routes = {
    "Mumbai to Pune": 500,
    "Delhi to Jaipur": 600,
    "Bangalore to Mysore": 400
}

bookings = {}  # ticket_id -> booking info
seats_per_route = {}  # route -> seats booked
next_ticket_id = 1  # for unique ticket IDs

# ---------------- Functions ----------------

def show_routes():
    print("\n--- Available Routes ---")
    for route, price in routes.items():
        booked_seats = seats_per_route.get(route, 0)
        print(f"{route} - ₹{price} (Seats Available: {40 - booked_seats})")

def book_ticket():
    global next_ticket_id
    print("\n--- Book Ticket ---")
    name = input("Enter Passenger Name: ")
    try:
        age = int(input("Enter Age: "))
    except:
        print("Invalid age input.")
        return

    mobile = input("Enter Mobile Number: ")

    print("\nAvailable Routes:")
    for route in routes:
        print(route)
    route = input("Enter Route: ")

    if route not in routes:
        print("Invalid Route.")
        return

    booked_seats = seats_per_route.get(route, 0)
    if booked_seats >= 40:
        print("Sorry, no seats available on this route.")
        return

    seat_number = booked_seats + 1
    ticket_id = f"T{next_ticket_id}"
    next_ticket_id += 1

    bookings[ticket_id] = {
        "name": name,
        "age": age,
        "mobile": mobile,
        "route": route,
        "seat": seat_number
    }

    seats_per_route[route] = seat_number

    print(f"Ticket booked successfully! Ticket ID: {ticket_id}, Seat Number: {seat_number}")

def view_ticket():
    print("\n--- View Ticket ---")
    ticket_id = input("Enter Ticket ID: ")
    if ticket_id in bookings:
        ticket = bookings[ticket_id]
        print(f"Passenger Name: {ticket['name']}")
        print(f"Age: {ticket['age']}")
        print(f"Mobile: {ticket['mobile']}")
        print(f"Route: {ticket['route']}")
        print(f"Seat Number: {ticket['seat']}")
    else:
        print("Ticket not found.")

def cancel_ticket():
    print("\n--- Cancel Ticket ---")
    ticket_id = input("Enter Ticket ID: ")
    if ticket_id in bookings:
        route = bookings[ticket_id]['route']
        del bookings[ticket_id]
        seats_per_route[route] -= 1
        print("Ticket cancelled successfully.")
    else:
        print("Ticket not found.")

# ---------------- Main Program ----------------

while True:
    print("\n====== Bus Reservation System ======")
    print("1. Show Available Routes")
    print("2. Book Ticket")
    print("3. View Ticket")
    print("4. Cancel Ticket")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == '1':
        show_routes()
    elif choice == '2':
        book_ticket()
    elif choice == '3':
        view_ticket()
    elif choice == '4':
        cancel_ticket()
    elif choice == '5':
        print("Exiting... Thank you!")
        break
    else:
        print("Invalid choice. Please try again.")

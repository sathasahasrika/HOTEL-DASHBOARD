import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date, datetime

DATA_FILE = "hotel.txt"
LATE_CHECKOUT_CHARGE = 500


def load_data():
    rooms = []
    bookings = []
    section = ""

    with open(DATA_FILE, "r") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            if line == "ROOMS":
                section = "rooms"
                continue

            if line == "BOOKINGS":
                section = "bookings"
                continue

            parts = line.split(",")

            if section == "rooms":
                room_no, room_type, price = parts
                rooms.append({
                    "room": room_no,
                    "type": room_type,
                    "price": float(price)
                })

            elif section == "bookings":
                guest_id, name, room, checkin, checkout, status, late = parts
                bookings.append({
                    "id": guest_id,
                    "name": name,
                    "room": room,
                    "checkin": datetime.strptime(checkin, "%Y-%m-%d").date(),
                    "checkout": datetime.strptime(checkout, "%Y-%m-%d").date(),
                    "status": status,
                    "late": late
                })

    return rooms, bookings


def calculate_data(rooms, bookings):
    today = date.today()

    total_rooms = len(rooms)
    occupied = set()
    revenue = 0
    checkins = 0

    room_prices = {r["room"]: r["price"] for r in rooms}

    for b in bookings:
        price = room_prices.get(b["room"], 0)
        nights = (b["checkout"] - b["checkin"]).days

        if nights < 0:
            raise ValueError("Invalid checkout date")

        revenue += price * nights

        if b["late"] == "YES":
            revenue += LATE_CHECKOUT_CHARGE

        if b["status"] == "YES" and b["checkin"] <= today < b["checkout"]:
            occupied.add(b["room"])

        if b["checkin"] == today:
            checkins += 1

    occupancy = (len(occupied) / total_rooms * 100) if total_rooms else 0

    average_price = (
        sum(r["price"] for r in rooms) / total_rooms
        if total_rooms else 0
    )

    return len(occupied), occupancy, revenue, checkins, average_price


def create_dashboard(root):
    root.title("Hotel Management Dashboard")
    root.geometry("850x550")
    root.configure(bg="#edf2f7")

    title = tk.Label(
        root, text="HOTEL MANAGEMENT DASHBOARD",
        font=("Arial", 22, "bold"),
        bg="#17365D", fg="white", pady=20
    )
    title.pack(fill="x")

    date_label = tk.Label(
        root, text="Today's Date: " + date.today().strftime("%d-%m-%Y"),
        font=("Arial", 12), bg="#edf2f7"
    )
    date_label.pack(pady=10)

    cards = tk.Frame(root, bg="#edf2f7")
    cards.pack(pady=20)

    def make_card(parent, heading, value, column):
        frame = tk.Frame(parent, bg="white", padx=25, pady=20,
                         highlightbackground="#cbd5e0",
                         highlightthickness=1)
        frame.grid(row=0, column=column, padx=10)

        tk.Label(
            frame, text=heading, font=("Arial", 12, "bold"),
            bg="white", fg="#17365D"
        ).pack()

        label = tk.Label(
            frame, text=value, font=("Arial", 20, "bold"),
            bg="white", fg="#008080"
        )
        label.pack(pady=10)
        return label

    occupied_label = make_card(cards, "Occupied Rooms", "0", 0)
    occupancy_label = make_card(cards, "Occupancy", "0%", 1)
    revenue_label = make_card(cards, "Total Revenue", "₹0", 2)

    checkin_label = tk.Label(
        root, text="Today's Check-ins: 0",
        font=("Arial", 16, "bold"),
        bg="#edf2f7", fg="#17365D"
    )
    checkin_label.pack(pady=15)

    average_label = tk.Label(
        root, text="Average Room Price: ₹0",
        font=("Arial", 13),
        bg="#edf2f7", fg="#333333"
    )
    average_label.pack(pady=5)

    status_label = tk.Label(
        root, text="",
        font=("Arial", 10), bg="#edf2f7", fg="green"
    )
    status_label.pack(pady=5)

    def refresh_dashboard():
        try:
            rooms, bookings = load_data()

            occupied, occupancy, revenue, checkins, average = (
                calculate_data(rooms, bookings)
            )

            occupied_label.config(text=str(occupied))
            occupancy_label.config(text=f"{occupancy:.2f}%")
            revenue_label.config(text=f"₹{revenue:,.2f}")
            checkin_label.config(text=f"Today's Check-ins: {checkins}")
            average_label.config(
                text=f"Average Room Price: ₹{average:,.2f}"
            )
            status_label.config(
                text="Dashboard refreshed successfully!"
            )

        except (FileNotFoundError, ValueError, KeyError) as error:
            messagebox.showerror("Data Error", str(error))

    refresh_button = tk.Button(
        root, text="REFRESH",
        font=("Arial", 13, "bold"),
        bg="#17365D", fg="white",
        padx=30, pady=10,
        command=refresh_dashboard
    )
    refresh_button.pack(pady=20)

    refresh_dashboard()
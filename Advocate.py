import mysql.connector
import csv

# Connect to MySQL database
conn = mysql.connector.connect(
    host="localhost",
    user="your_username",       # replace with your MySQL username
    password="your_password",   # replace with your MySQL password
    database="ADVOCATE_MANAGEMENT"
)
cursor = conn.cursor()

# Function to add a new appointment
def add_appointment():
    print("\n--- Add New Appointment ---")
    adv_name = input("Advocate Name: ")
    specialization = input("Specialization: ")
    phone = input("Advocate Phone: ")
    email = input("Advocate Email: ")
    client_name = input("Client Name: ")
    clt_phone = input("Client Phone: ")
    clt_email = input("Client Email: ")
    appt_date = input("Appointment Date (YYYY-MM-DD): ")
    appt_time = input("Appointment Time (HH:MM:SS): ")
    status = input("Status [default: PENDING]:")

    query = '''
        INSERT INTO Advocates (
            Adv_name, Specialization, Phone, Email,
            Client_name, Clt_phone, Clt_email,
            Appt_date, Appt_time, Status
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    '''
    values = (adv_name, specialization, phone, email,
              client_name, clt_phone, clt_email,
              appt_date, appt_time, status)
    cursor.execute(query, values)
    conn.commit()
    print("Appointment added successfully!")

# Function to view all appointments
def view_appointments():
    print("\n--- All Appointment ---")
    cursor.execute("SELECT * FROM Advocates")
    rows = cursor.fetchall()
    for row in rows:
        print(row)

# Function to export appointments to CSV
def export_appointments():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Advocates")
    rows = cursor.fetchall()
    conn.close()

    # You can manually insert your desired file path below
    # Example: with open("your_path_here.csv", "w", newline="") as f:
    with open("C:\\Users\\Administrator\\Desktop\\pycharm\\Advocates.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "Appt_id", "Adv_name", "Specialization", "Phone", "Email",
            "Client_name", "Clt_phone", "Clt_email",
            "Appt_date", "Appt_time", "Status"
        ])
        writer.writerows(rows)
        print("Data exported to CSV")


# Main menu
def main():
    while True:
        print("\n Advocate Appointment Management")
        print("1. Add Appointment")
        print("2. View Appointment")
        print("3. Export to CSV")
        print("4. Exit")
        choice = input("Choose an option: ")

        if choice == '1':
            add_appointment()
        elif choice == '2':
            view_appointment()
        elif choice == '3':
            export_to_csv()
        elif choice == '4':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()

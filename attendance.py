attendance = [
    {
        "employee_id": 101,
        "employee_name": "Ravi",
        "date": "2026-12-15",
        "check_in": "09:00 AM",
        "check_out": "06:00 PM",
        "status": "Present"
    },
    {
        "employee_id": 102,
        "employee_name": "Priya",
        "date": "2026-12-15",
        "check_in": "09:15 AM",
        "check_out": "06:00 PM",
        "status": "Present"
    },
    {
        "employee_id": 103,
        "employee_name": "Kiran",
        "date": "2026-12-15",
        "check_in": "09:10 AM",
        "check_out": "06:00 PM",
        "status": "Present"
    },
    {
        "employee_id": 104,
        "employee_name": "Nissi",
        "date": "2026-12-15",
        "check_in": "09:30 AM",
        "check_out": "06:00 PM",
        "status": "Present"
    }
]
print("SMART HR ATTENDANCE RECORDS")
print("----------------------------")

# Display all employee records
for employee in attendance:
    print("Employee ID:", employee["employee_id"])
    print("Employee Name:", employee["employee_name"])
    print("Date:", employee["date"])
    print("Check In:", employee["check_in"])
    print("Check Out:", employee["check_out"])
    print("Status:", employee["status"])
    print("----------------------------")


# Commit 2: Attendance Summary
def attendance_summary(attendance):
    total_employees = len(attendance)
    present_count = 0
    absent_count = 0

    for employee in attendance:
        if employee["status"] == "Present":
            present_count += 1
        elif employee["status"] == "Absent":
            absent_count += 1

    print("\n--- Attendance Summary ---")
    print("Total Employees:", total_employees)
    print("Present Employees:", present_count)
    print("Absent Employees:", absent_count)


attendance_summary(attendance)

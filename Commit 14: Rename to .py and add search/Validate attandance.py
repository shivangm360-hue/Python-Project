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
for employee in attendance:
    print("Employee ID:", employee["employee_id"])
    print("Employee Name:", employee["employee_name"])
    print("Date:", employee["date"])
    print("Check In:", employee["check_in"])
    print("Check Out:", employee["check_out"])
    print("Status:", employee["status"])
    print("----------------------------")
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
def check_employee_status(employee_id, attendance):
    for employee in attendance:
        if employee["employee_id"] == employee_id:
            print("\n--- Employee Attendance Status ---")
            print("Employee ID:", employee["employee_id"])
            print("Employee Name:", employee["employee_name"])
            print("Attendance Status:", employee["status"])
            return
    print("Employee not found")
check_employee_status(102, attendance)
leave_requests = [
    {
        "employee_id": 101,
        "employee_name": "Ravi",
        "leave_type": "Sick Leave",
        "reason": "Not feeling well",
        "status": "Pending"
    },
    {
        "employee_id": 102,
        "employee_name": "Priya",
        "leave_type": "Casual Leave",
        "reason": "Personal work",
        "status": "Pending"
    },
    {
        "employee_id": 103,
        "employee_name": "Kiran",
        "leave_type": "Earned Leave",
        "reason": "Family function",
        "status": "Pending"
    },
    {
        "employee_id": 104,
        "employee_name": "Nissi",
        "leave_type": "Sick Leave",
        "reason": "Health reason",
        "status": "Pending"
    }
]
def display_leave_requests(requests):
    print("\n--- Employee Leave Requests ---")
    for request in requests:
        print("Employee ID:", request["employee_id"])
        print("Employee Name:", request["employee_name"])
        print("Leave Type:", request["leave_type"])
        print("Reason:", request["reason"])
        print("Leave Status:", request["status"])
        print("----------------------------")
display_leave_requests(leave_requests)

def update_leave_status(employee_id, new_status, requests):
    for request in requests:
        if request["employee_id"] == employee_id:
            request["status"] = new_status
            print("\n--- Leave Status Updated ---")
            print("Employee ID:", request["employee_id"])
            print("Employee Name:", request["employee_name"])
            print("New Leave Status:", request["status"])
            return
    print("Leave request not found")
update_leave_status(101, "Approved", leave_requests)
update_leave_status(103, "Rejected", leave_requests)
def attendance_and_leave_summary(attendance_list, requests):
    present = 0
    absent = 0
    for employee in attendance_list:
        status = employee["status"].strip().lower()
        if status == "present":
            present += 1
        elif status == "absent":
            absent += 1

    approved = 0
    rejected = 0
    pending = 0
    for request in requests:
        status = request["status"].strip().lower()
        if status == "approved":
            approved += 1
        elif status == "rejected":
            rejected += 1
        elif status == "pending":
            pending += 1

    print("\n--- Attendance & Leave Summary ---")
    print("Total Attendance Records:", len(attendance_list))
    print("Present:", present)
    print("Absent:", absent)
    print("Total Leave Requests:", len(requests))
    print("Approved Leaves:", approved)
    print("Rejected Leaves:", rejected)
    print("Pending Leaves:", pending)

attendance_and_leave_summary(attendance, leave_requests)
from datetime import datetime

def check_late_employees(attendance_list, cutoff="09:00 AM"):
    cutoff_time = datetime.strptime(cutoff, "%I:%M %p")
    print(f"\n--- Late Check-In Report (After {cutoff}) ---")
    late_count = 0

    for employee in attendance_list:
        check_in_str = str(employee.get("check_in") or "").strip()
        if not check_in_str:
            continue

        try:
            check_in_time = datetime.strptime(check_in_str, "%I:%M %p")
        except ValueError:
            continue

        if check_in_time > cutoff_time:
            late_count += 1
            minutes_late = int((check_in_time - cutoff_time).total_seconds() // 60)
            print(
                f"ID: {employee['employee_id']} | "
                f"Name: {employee['employee_name']} | "
                f"Check-In: {check_in_str} | "
                f"Late by: {minutes_late} min"
            )

    if late_count == 0:
        print("No late check-ins found.")
    else:
        print("Total Late Employees:", late_count)

check_late_employees(attendance, "09:00 AM")
from datetime import datetime

def calculate_working_hours(attendance_list, standard_hours=8):
    print(f"\n--- Working Hours & Overtime Report (Standard: {standard_hours} hrs) ---")
    standard_minutes = int(standard_hours * 60)
    processed_count = 0

    for employee in attendance_list:
        check_in_str = str(employee.get("check_in") or "").strip()
        check_out_str = str(employee.get("check_out") or "").strip()
        if not check_in_str or not check_out_str:
            continue

        try:
            check_in_time = datetime.strptime(check_in_str, "%I:%M %p")
            check_out_time = datetime.strptime(check_out_str, "%I:%M %p")
        except ValueError:
            continue

        if check_out_time <= check_in_time:
            continue

        processed_count += 1
        total_minutes = int((check_out_time - check_in_time).total_seconds() // 60)
        hours, mins = divmod(total_minutes, 60)

        overtime_minutes = max(0, total_minutes - standard_minutes)
        ot_hours, ot_mins = divmod(overtime_minutes, 60)

        print(
            f"ID: {employee['employee_id']} | "
            f"Name: {employee['employee_name']} | "
            f"Worked: {hours} hr {mins} min | "
            f"Overtime: {ot_hours} hr {ot_mins} min"
        )

    if processed_count == 0:
        print("No valid check-in/check-out records found.")
    else:
        print("Total Employees Processed:", processed_count)

calculate_working_hours(attendance, standard_hours=8)
def filter_attendance(attendance_list, target_date=None, target_status=None):
    print("\n--- Filtered Attendance Records ---")
    matched = []

    for employee in attendance_list:
        emp_date = str(employee.get("date") or "").strip()
        emp_status = str(employee.get("status") or "").strip().lower()

        if target_date and emp_date != target_date.strip():
            continue
        if target_status and emp_status != target_status.strip().lower():
            continue

        matched.append(employee)
        print(
            f"ID: {employee.get('employee_id')} | "
            f"Name: {employee.get('employee_name')} | "
            f"Date: {emp_date} | "
            f"Check-In: {employee.get('check_in')} | "
            f"Status: {employee.get('status')}"
        )

    if not matched:
        print("No matching attendance records found.")
    else:
        print("Total Matching Records:", len(matched))

    return matched

filter_attendance(attendance, target_date="2026-12-15", target_status="Present")
filter_attendance(attendance, target_status="Absent")
def filter_leaves_by_status(requests, target_status=None, leave_type=None):
    print("\n--- Filtered Leave Requests ---")
    matched = []

    for request in requests:
        req_status = str(request.get("status") or "").strip().lower()
        req_type = str(request.get("leave_type") or "").strip().lower()

        if target_status and req_status != target_status.strip().lower():
            continue
        if leave_type and req_type != leave_type.strip().lower():
            continue

        matched.append(request)
        print(
            f"ID: {request.get('employee_id')} | "
            f"Name: {request.get('employee_name')} | "
            f"Type: {request.get('leave_type')} | "
            f"Reason: {request.get('reason')} | "
            f"Status: {request.get('status')}"
        )

    if not matched:
        print("No matching leave requests found.")
    else:
        print("Total Matching Leave Requests:", len(matched))

    return matched

filter_leaves_by_status(leave_requests, target_status="Pending")
filter_leaves_by_status(leave_requests, leave_type="Sick Leave")
def generate_employee_report(employee_id, attendance_list, requests):
    emp_attendance = [
        record for record in attendance_list
        if record.get("employee_id") == employee_id
    ]
    emp_leaves = [
        req for req in requests
        if req.get("employee_id") == employee_id
    ]

    if not emp_attendance and not emp_leaves:
        print(f"\nNo attendance or leave records found for Employee ID: {employee_id}")
        return

    emp_name = (
        emp_attendance[0].get("employee_name", "Unknown")
        if emp_attendance
        else emp_leaves[0].get("employee_name", "Unknown")
    )

    print(f"\n=== Employee Full Report: {emp_name} (ID: {employee_id}) ===")

    if emp_attendance:
        present_days = sum(
            1 for r in emp_attendance
            if str(r.get("status") or "").strip().lower() == "present"
        )
        total_days = len(emp_attendance)
        attendance_pct = (present_days / total_days) * 100
        print(f"Attendance Rate: {attendance_pct:.1f}% ({present_days}/{total_days} days present)")
        print("Attendance History:")
        for r in emp_attendance:
            print(
                f"  - Date: {r.get('date')} | "
                f"In: {r.get('check_in')} | "
                f"Out: {r.get('check_out')} | "
                f"Status: {r.get('status')}"
            )
    else:
        print("Attendance History: No records")

    if emp_leaves:
        print("Leave History:")
        for req in emp_leaves:
            print(
                f"  - Type: {req.get('leave_type')} | "
                f"Reason: {req.get('reason')} | "
                f"Status: {req.get('status')}"
            )
    else:
        print("Leave History: No requests")

generate_employee_report(101, attendance, leave_requests)
generate_employee_report(102, attendance, leave_requests)
import csv
import json

def export_reports(
    attendance_list,
    requests,
    csv_file="attendance_report.csv",
    json_file="employee_summary.json",
):
    attendance_fields = [
        "employee_id",
        "employee_name",
        "date",
        "check_in",
        "check_out",
        "status",
    ]
    with open(csv_file, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file, fieldnames=attendance_fields, extrasaction="ignore"
        )
        writer.writeheader()
        writer.writerows(attendance_list)

    report_data = {
        "total_attendance_records": len(attendance_list),
        "total_leave_requests": len(requests),
        "attendance": attendance_list,
        "leave_requests": requests,
    }
    with open(json_file, mode="w", encoding="utf-8") as file:
        json.dump(report_data, file, indent=4)

    print("\n--- Reports Exported Successfully ---")
    print("CSV file saved:", csv_file)
    print("JSON file saved:", json_file)

export_reports(attendance, leave_requests)
from datetime import datetime


def add_new_attendance(
    attendance_list,
    employee_id,
    employee_name,
    date,
    check_in="",
    check_out="",
    status="Present",
):
    if not isinstance(employee_id, int) or isinstance(employee_id, bool) or employee_id <= 0:
        print("Invalid employee ID.")
        return False

    employee_name = str(employee_name or "").strip()
    date_str = str(date or "").strip()
    check_in_str = str(check_in or "").strip()
    check_out_str = str(check_out or "").strip()
    status_str = str(status or "").strip().title()

    valid_statuses = {"Present", "Absent", "Half Day", "Late"}
    if not employee_name or status_str not in valid_statuses:
        print("Invalid employee name or attendance status.")
        return False

    try:
        datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format. Use YYYY-MM-DD.")
        return False

    for record in attendance_list:
        if (
            record.get("employee_id") == employee_id
            and str(record.get("date") or "").strip() == date_str
        ):
            print(f"Duplicate entry: ID {employee_id} already marked on {date_str}.")
            return False

    if status_str != "Absent":
        try:
            in_time = datetime.strptime(check_in_str, "%I:%M %p")
            out_time = datetime.strptime(check_out_str, "%I:%M %p")
        except ValueError:
            print("Invalid time format. Use HH:MM AM/PM.")
            return False

        if out_time <= in_time:
            print("Check-out time must be after check-in time.")
            return False

    new_record = {
        "employee_id": employee_id,
        "employee_name": employee_name,
        "date": date_str,
        "check_in": check_in_str,
        "check_out": check_out_str,
        "status": status_str,
    }
    attendance_list.append(new_record)
    print(f"Added attendance: {employee_name} (ID: {employee_id}) on {date_str} - {status_str}")
    return True


def add_leave_request(
    requests,
    employee_id,
    employee_name,
    leave_type,
    reason,
    status="Pending",
):
    if not isinstance(employee_id, int) or isinstance(employee_id, bool) or employee_id <= 0:
        print("Invalid employee ID.")
        return False

    employee_name = str(employee_name or "").strip()
    leave_type_str = str(leave_type or "").strip()
    reason_str = str(reason or "").strip()
    status_str = str(status or "").strip().title()

    valid_statuses = {"Pending", "Approved", "Rejected"}
    if (
        not employee_name
        or not leave_type_str
        or not reason_str
        or status_str not in valid_statuses
    ):
        print("Invalid leave request details.")
        return False

    for req in requests:
        if (
            req.get("employee_id") == employee_id
            and str(req.get("leave_type") or "").strip().lower() == leave_type_str.lower()
            and str(req.get("status") or "").strip().lower() == "pending"
        ):
            print(f"Duplicate pending {leave_type_str} already exists for ID {employee_id}.")
            return False

    new_request = {
        "employee_id": employee_id,
        "employee_name": employee_name,
        "leave_type": leave_type_str,
        "reason": reason_str,
        "status": status_str,
    }
    requests.append(new_request)
    print(f"Added leave request: {employee_name} (ID: {employee_id}) - {leave_type_str} ({status_str})")
    return True

add_new_attendance(attendance, 105, "Arjun", "2026-12-26", "09:05 AM", "06:00 PM", "Present")
add_new_attendance(attendance, 101, "Ravi", "2026-12-15", "09:00 AM", "06:00 PM", "Present")
add_leave_request(leave_requests, 105, "Arjun", "Casual Leave", "Personal travel")
def search_employee(query, attendance_list, requests):
    if query is None or isinstance(query, bool):
        print("Please provide a valid employee ID or name to search.")
        return {"attendance": [], "leave_requests": []}

    query_str = str(query).strip()
    if not query_str:
        print("Please provide a valid employee ID or name to search.")
        return {"attendance": [], "leave_requests": []}

    query_lower = query_str.lower()
    is_id_search = query_str.isdigit()
    target_id = int(query_str) if is_id_search else None

    matched_attendance = []
    for record in attendance_list:
        rec_id = record.get("employee_id")
        rec_name = str(record.get("employee_name") or "").strip().lower()
        if (is_id_search and rec_id == target_id) or (
            not is_id_search and query_lower in rec_name
        ):
            matched_attendance.append(record)

    matched_leaves = []
    for req in requests:
        req_id = req.get("employee_id")
        req_name = str(req.get("employee_name") or "").strip().lower()
        if (is_id_search and req_id == target_id) or (
            not is_id_search and query_lower in req_name
        ):
            matched_leaves.append(req)

    print(f"\n--- Search Results for '{query_str}' ---")
    if not matched_attendance and not matched_leaves:
        print("No matching employee records found.")
        return {"attendance": [], "leave_requests": []}

    if matched_attendance:
        print("Attendance Records:")
        for record in matched_attendance:
            print(
                f"  - ID: {record.get('employee_id')} | "
                f"Name: {record.get('employee_name')} | "
                f"Date: {record.get('date')} | "
                f"Status: {record.get('status')}"
            )

    if matched_leaves:
        print("Leave Requests:")
        for req in matched_leaves:
            print(
                f"  - ID: {req.get('employee_id')} | "
                f"Name: {req.get('employee_name')} | "
                f"Type: {req.get('leave_type')} | "
                f"Status: {req.get('status')}"
            )

    return {"attendance": matched_attendance, "leave_requests": matched_leaves}


def delete_attendance_record(attendance_list, employee_id, date):
    if not isinstance(employee_id, int) or isinstance(employee_id, bool) or employee_id <= 0:
        print("Invalid employee ID.")
        return False

    date_str = str(date or "").strip()
    if not date_str:
        print("Invalid date.")
        return False

    for index, record in enumerate(attendance_list):
        if (
            record.get("employee_id") == employee_id
            and str(record.get("date") or "").strip() == date_str
        ):
            removed = attendance_list.pop(index)
            print(
                f"\nDeleted attendance record: {removed.get('employee_name')} "
                f"(ID: {employee_id}) on {date_str}"
            )
            return True

    print(f"\nNo attendance record found for ID {employee_id} on {date_str}.")
    return False


search_employee("Priya", attendance, leave_requests)
search_employee(103, attendance, leave_requests)
delete_attendance_record(attendance, 105, "2026-12-26")

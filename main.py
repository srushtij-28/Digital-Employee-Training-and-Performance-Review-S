from employee_system.manager import EmployeeManager


manager = EmployeeManager()


def separator():
    print("-" * 65)


def show_employees():
    separator()
    print("EMPLOYEE RECORDS")
    separator()

    employees = manager.get_employees()

    if not employees:
        print("No employees found.")
        return

    for employee in employees:
        print(
            f"ID: {employee['id']} | Name: {employee['name']} | "
            f"Department: {employee['department']}"
        )
        print(
            f"Designation: {employee['designation']} | "
            f"Email: {employee['email']} | "
            f"Status: {employee['status']}"
        )


def show_trainings():
    separator()
    print("TRAINING PROGRAMS")
    separator()

    if not manager.trainings:
        print("No training programs found.")
        return

    for training in manager.trainings:
        print(
            f"ID: {training['id']} | Title: {training['title']} | "
            f"Category: {training['category']}"
        )
        print(
            f"Trainer: {training['trainer']} | "
            f"Duration: {training['duration_days']} days | "
            f"Status: {training['status']}"
        )


def show_enrollments():
    separator()
    print("TRAINING ENROLLMENTS")
    separator()

    if not manager.enrollments:
        print("No enrollments found.")
        return

    for enrollment in manager.enrollments:
        employee = next(
            (
                item for item in manager.employees
                if item["id"] == enrollment["employee_id"]
            ),
            None
        )
        training = next(
            (
                item for item in manager.trainings
                if item["id"] == enrollment["training_id"]
            ),
            None
        )

        employee_name = employee["name"] if employee else "Unknown"
        training_name = training["title"] if training else "Unknown"

        print(
            f"ID: {enrollment['id']} | Employee: {employee_name} | "
            f"Training: {training_name} | "
            f"Status: {enrollment['status']} | "
            f"Score: {enrollment['score']}"
        )


def add_employee():
    employee = manager.add_employee(
        input("Employee name: "),
        input("Department: "),
        input("Designation: "),
        input("Email: ")
    )

    print(f"Employee added successfully. ID: {employee['id']}")


def update_employee():
    show_employees()
    employee_id = input("Enter employee ID: ").strip()

    employee = next(
        (
            item for item in manager.employees
            if item["id"] == employee_id
        ),
        None
    )

    if not employee:
        raise ValueError("Employee not found.")

    manager.update_employee(
        employee_id,
        input(f"Name [{employee['name']}]: ") or employee["name"],
        input(
            f"Department [{employee['department']}]: "
        ) or employee["department"],
        input(
            f"Designation [{employee['designation']}]: "
        ) or employee["designation"],
        input(f"Email [{employee['email']}]: ") or employee["email"]
    )

    print("Employee updated successfully.")


def deactivate_employee():
    show_employees()
    employee_id = input("Enter employee ID: ").strip()

    manager.deactivate_employee(employee_id)
    print("Employee deactivated successfully.")


def add_training():
    training = manager.add_training(
        input("Training title: "),
        input("Category: "),
        input("Trainer name: "),
        input("Duration in days: "),
        input("Description: ")
    )

    print(f"Training added successfully. ID: {training['id']}")


def change_training_status():
    show_trainings()
    training_id = input("Enter training ID: ").strip()

    training = manager.update_training_status(
        training_id,
        input("Enter new status (Active/Inactive): ")
    )

    print(f"Training status updated to {training['status']}.")


def register_enrollment():
    show_employees()
    show_trainings()

    enrollment = manager.enroll_employee(
        input("Employee ID: ").strip(),
        input("Training ID: ").strip()
    )

    print(f"Enrollment successful. ID: {enrollment['id']}")


def complete_training():
    show_enrollments()

    enrollment_id = input("Enter enrollment ID: ").strip()
    score = input("Enter assessment score (0-100): ")

    manager.complete_training(enrollment_id, score)
    print("Training completed successfully.")


def add_review():
    show_employees()

    employee_id = input("Employee ID: ").strip()

    review = manager.add_performance_review(
        employee_id,
        input("Review date (YYYY-MM-DD): "),
        input("Technical score (0-100): "),
        input("Communication score (0-100): "),
        input("Teamwork score (0-100): "),
        input("Remarks: "),
        input("Reviewer name: ")
    )

    print(
        f"Review added successfully. "
        f"Average score: {review['average_score']}"
    )


def search_employee():
    keyword = input("Enter employee name or department: ")
    results = manager.search_employees(keyword)

    separator()
    print("SEARCH RESULTS")
    separator()

    if not results:
        print("No matching employees found.")
        return

    for employee in results:
        print(
            f"{employee['id']} | {employee['name']} | "
            f"{employee['department']} | {employee['designation']}"
        )


def employee_history():
    show_employees()
    employee_id = input("Enter employee ID: ").strip()

    history = manager.get_employee_training_history(employee_id)

    separator()
    print("EMPLOYEE TRAINING HISTORY")
    separator()

    if not history:
        print("No training history found.")
        return

    for item in history:
        print(
            f"Enrollment ID: {item['id']} | "
            f"Training ID: {item['training_id']} | "
            f"Status: {item['status']} | Score: {item['score']}"
        )


def employee_reviews():
    show_employees()
    employee_id = input("Enter employee ID: ").strip()

    reviews = manager.get_employee_reviews(employee_id)

    separator()
    print("EMPLOYEE PERFORMANCE REVIEWS")
    separator()

    if not reviews:
        print("No performance reviews found.")
        return

    for review in reviews:
        print(
            f"Date: {review['review_date']} | "
            f"Technical: {review['technical_score']} | "
            f"Communication: {review['communication_score']} | "
            f"Teamwork: {review['teamwork_score']} | "
            f"Average: {review['average_score']}"
        )
        print(f"Reviewer: {review['reviewer']}")
        print(f"Remarks: {review['remarks']}")
        separator()

    average = manager.get_employee_average(employee_id)
    print(f"Overall review average: {average}")


def dashboard():
    summary = manager.get_summary()

    separator()
    print("EMPLOYEE MANAGEMENT DASHBOARD")
    separator()

    for key, value in summary.items():
        print(f"{key.replace('_', ' ').title()}: {value}")


def export_report():
    path = manager.export_report()
    print(f"Report exported successfully: {path}")


def main():
    actions = {
        "1": add_employee,
        "2": show_employees,
        "3": update_employee,
        "4": deactivate_employee,
        "5": add_training,
        "6": show_trainings,
        "7": change_training_status,
        "8": register_enrollment,
        "9": show_enrollments,
        "10": complete_training,
        "11": add_review,
        "12": search_employee,
        "13": employee_history,
        "14": employee_reviews,
        "15": dashboard,
        "16": export_report
    }

    options = [
        "Add Employee",
        "View Employees",
        "Update Employee",
        "Deactivate Employee",
        "Add Training Program",
        "View Training Programs",
        "Update Training Status",
        "Enroll Employee in Training",
        "View Enrollments",
        "Complete Training",
        "Add Performance Review",
        "Search Employee",
        "View Employee Training History",
        "View Employee Performance Reviews",
        "Dashboard Summary",
        "Export CSV Report"
    ]

    while True:
        print("\n")
        separator()
        print("DIGITAL EMPLOYEE TRAINING AND PERFORMANCE REVIEW SYSTEM")
        separator()

        for number, option in enumerate(options, start=1):
            print(f"{number}. {option}")

        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "0":
            print("Thank you for using the system.")
            break

        action = actions.get(choice)

        if action is None:
            print("Invalid choice.")
            continue

        try:
            action()
        except ValueError as error:
            print(f"Error: {error}")
        except OSError as error:
            print(f"File error: {error}")


if __name__ == "__main__":
    main()

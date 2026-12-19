import csv
from datetime import date
from pathlib import Path
from uuid import uuid4

from .storage import load_data, save_data


class EmployeeManager:

    def __init__(self):
        self.employees = load_data("employees.json")
        self.trainings = load_data("trainings.json")
        self.enrollments = load_data("enrollments.json")
        self.reviews = load_data("reviews.json")

    def _save(self, filename, records):
        save_data(filename, records)

    @staticmethod
    def _required(value, field):
        value = str(value).strip()

        if not value:
            raise ValueError(f"{field} is required.")

        return value

    @staticmethod
    def _find(records, record_id, label):
        for record in records:
            if record["id"] == record_id:
                return record

        raise ValueError(f"{label} not found.")

    @staticmethod
    def _parse_date(value):
        try:
            return date.fromisoformat(value)
        except (ValueError, TypeError):
            raise ValueError("Date must use YYYY-MM-DD format.")

    @staticmethod
    def _score(value, field):
        try:
            number = float(value)
        except (ValueError, TypeError):
            raise ValueError(f"{field} must be numeric.")

        if not 0 <= number <= 100:
            raise ValueError(f"{field} must be between 0 and 100.")

        return round(number, 2)

    def add_employee(self, name, department, designation, email):
        name = self._required(name, "Employee name")
        department = self._required(department, "Department")
        designation = self._required(designation, "Designation")
        email = self._required(email, "Email")

        if "@" not in email or "." not in email.split("@")[-1]:
            raise ValueError("Enter a valid email address.")

        if any(
            employee["email"].lower() == email.lower()
            for employee in self.employees
        ):
            raise ValueError("Employee email already exists.")

        employee = {
            "id": uuid4().hex[:8].upper(),
            "name": name,
            "department": department,
            "designation": designation,
            "email": email,
            "joining_date": date.today().isoformat(),
            "status": "Active"
        }

        self.employees.append(employee)
        self._save("employees.json", self.employees)

        return employee

    def update_employee(self, employee_id, name, department,
                        designation, email):
        employee = self._find(
            self.employees, employee_id, "Employee"
        )

        name = self._required(name, "Employee name")
        department = self._required(department, "Department")
        designation = self._required(designation, "Designation")
        email = self._required(email, "Email")

        if "@" not in email or "." not in email.split("@")[-1]:
            raise ValueError("Enter a valid email address.")

        if any(
            item["id"] != employee_id
            and item["email"].lower() == email.lower()
            for item in self.employees
        ):
            raise ValueError("Another employee uses this email.")

        employee.update({
            "name": name,
            "department": department,
            "designation": designation,
            "email": email
        })

        self._save("employees.json", self.employees)
        return employee

    def deactivate_employee(self, employee_id):
        employee = self._find(
            self.employees, employee_id, "Employee"
        )

        employee["status"] = "Inactive"
        self._save("employees.json", self.employees)

    def add_training(self, title, category, trainer,
                     duration_days, description):
        title = self._required(title, "Training title")
        category = self._required(category, "Category")
        trainer = self._required(trainer, "Trainer")
        description = self._required(description, "Description")

        try:
            duration_days = int(duration_days)
        except (ValueError, TypeError):
            raise ValueError("Duration must be a whole number.")

        if duration_days < 1:
            raise ValueError("Training duration must be at least one day.")

        training = {
            "id": uuid4().hex[:8].upper(),
            "title": title,
            "category": category,
            "trainer": trainer,
            "duration_days": duration_days,
            "description": description,
            "created_at": date.today().isoformat(),
            "status": "Active"
        }

        self.trainings.append(training)
        self._save("trainings.json", self.trainings)

        return training

    def update_training_status(self, training_id, status):
        training = self._find(
            self.trainings, training_id, "Training"
        )

        status = self._required(status, "Status").title()

        if status not in {"Active", "Inactive"}:
            raise ValueError("Status must be Active or Inactive.")

        training["status"] = status
        self._save("trainings.json", self.trainings)

        return training

    def enroll_employee(self, employee_id, training_id):
        employee = self._find(
            self.employees, employee_id, "Employee"
        )
        training = self._find(
            self.trainings, training_id, "Training"
        )

        if employee["status"] != "Active":
            raise ValueError("Inactive employees cannot enroll.")

        if training["status"] != "Active":
            raise ValueError("This training program is inactive.")

        for enrollment in self.enrollments:
            if (
                enrollment["employee_id"] == employee_id
                and enrollment["training_id"] == training_id
            ):
                if enrollment["status"] != "Completed":
                    raise ValueError(
                        "Employee is already enrolled in this training."
                    )

        enrollment = {
            "id": uuid4().hex[:8].upper(),
            "employee_id": employee_id,
            "training_id": training_id,
            "enrollment_date": date.today().isoformat(),
            "completion_date": None,
            "score": None,
            "status": "Enrolled"
        }

        self.enrollments.append(enrollment)
        self._save("enrollments.json", self.enrollments)

        return enrollment

    def complete_training(self, enrollment_id, score):
        enrollment = self._find(
            self.enrollments, enrollment_id, "Enrollment"
        )

        if enrollment["status"] == "Completed":
            raise ValueError("Training is already completed.")

        score = self._score(score, "Assessment score")

        enrollment.update({
            "score": score,
            "completion_date": date.today().isoformat(),
            "status": "Completed"
        })

        self._save("enrollments.json", self.enrollments)
        return enrollment

    def add_performance_review(
        self, employee_id, review_date,
        technical_score, communication_score,
        teamwork_score, remarks, reviewer
    ):
        self._find(self.employees, employee_id, "Employee")

        parsed_date = self._parse_date(review_date)

        if parsed_date > date.today():
            raise ValueError("Review date cannot be in the future.")

        technical_score = self._score(
            technical_score, "Technical score"
        )
        communication_score = self._score(
            communication_score, "Communication score"
        )
        teamwork_score = self._score(
            teamwork_score, "Teamwork score"
        )

        remarks = self._required(remarks, "Remarks")
        reviewer = self._required(reviewer, "Reviewer")

        average = round(
            (
                technical_score
                + communication_score
                + teamwork_score
            ) / 3,
            2
        )

        review = {
            "id": uuid4().hex[:8].upper(),
            "employee_id": employee_id,
            "review_date": review_date,
            "technical_score": technical_score,
            "communication_score": communication_score,
            "teamwork_score": teamwork_score,
            "average_score": average,
            "remarks": remarks,
            "reviewer": reviewer
        }

        self.reviews.append(review)
        self._save("reviews.json", self.reviews)

        return review

    def search_employees(self, keyword):
        keyword = keyword.strip().lower()

        if not keyword:
            return self.get_employees()

        return [
            employee for employee in self.employees
            if keyword in employee["name"].lower()
            or keyword in employee["department"].lower()
            or keyword in employee["designation"].lower()
        ]

    def get_employees(self):
        return sorted(
            self.employees,
            key=lambda item: item["name"].lower()
        )

    def get_active_enrollments(self):
        return [
            item for item in self.enrollments
            if item["status"] == "Enrolled"
        ]

    def get_completed_enrollments(self):
        return [
            item for item in self.enrollments
            if item["status"] == "Completed"
        ]

    def get_employee_training_history(self, employee_id):
        self._find(self.employees, employee_id, "Employee")

        return [
            item for item in self.enrollments
            if item["employee_id"] == employee_id
        ]

    def get_employee_reviews(self, employee_id):
        self._find(self.employees, employee_id, "Employee")

        return [
            item for item in self.reviews
            if item["employee_id"] == employee_id
        ]

    def get_employee_average(self, employee_id):
        reviews = self.get_employee_reviews(employee_id)

        if not reviews:
            return None

        return round(
            sum(item["average_score"] for item in reviews)
            / len(reviews),
            2
        )

    def get_summary(self):
        return {
            "total_employees": len(self.employees),
            "active_employees": sum(
                item["status"] == "Active"
                for item in self.employees
            ),
            "total_training_programs": len(self.trainings),
            "total_enrollments": len(self.enrollments),
            "pending_trainings": len(self.get_active_enrollments()),
            "completed_trainings": len(self.get_completed_enrollments()),
            "total_performance_reviews": len(self.reviews)
        }

    def export_report(self):
        reports_dir = (
            Path(__file__).resolve().parent.parent / "reports"
        )
        reports_dir.mkdir(exist_ok=True)

        file_path = reports_dir / "employee_performance_report.csv"

        employees = {
            item["id"]: item for item in self.employees
        }
        trainings = {
            item["id"]: item for item in self.trainings
        }

        fields = [
            "employee_name",
            "department",
            "training_title",
            "enrollment_date",
            "completion_date",
            "assessment_score",
            "training_status"
        ]

        with file_path.open(
            "w", newline="", encoding="utf-8"
        ) as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()

            for enrollment in self.enrollments:
                employee = employees.get(
                    enrollment["employee_id"], {}
                )
                training = trainings.get(
                    enrollment["training_id"], {}
                )

                writer.writerow({
                    "employee_name": employee.get("name", "Unknown"),
                    "department": employee.get("department", ""),
                    "training_title": training.get("title", "Unknown"),
                    "enrollment_date": enrollment["enrollment_date"],
                    "completion_date": enrollment["completion_date"] or "",
                    "assessment_score": (
                        enrollment["score"]
                        if enrollment["score"] is not None else ""
                    ),
                    "training_status": enrollment["status"]
                })

        return file_path

# Digital Employee Training and Performance Review System

A Python application for managing employee details, training programs,
employee enrollments, assessments, and performance reviews.

## Features

- Employee registration and management
- Training program management
- Employee training enrollment
- Training completion tracking
- Assessment score recording
- Performance review management
- Technical, communication, and teamwork scoring
- Average performance calculation
- Employee search
- Training history
- Employee performance reports
- Dashboard summary
- CSV report generation
- JSON file storage

## Technologies Used

- Python
- Object-Oriented Programming
- JSON
- CSV
- File Handling
- Exception Handling
- Date Handling

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

Navigate to the project folder:

```bash
cd Employee_Training_Performance_System
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Run the application:

```bash
python main.py
```

No external packages are required.

## Application Workflow

1. Register employees.
2. Add training programs.
3. Enroll employees in training.
4. Record training completion and assessment scores.
5. Add employee performance reviews.
6. View employee training history.
7. Review employee performance results.
8. Export training records to CSV.

## Example Employee

- Name: Rahul Sharma
- Department: IT
- Designation: Python Developer
- Email: rahul@example.com

## Example Training Program

- Title: Python Programming
- Category: Technical
- Trainer: Training Department
- Duration: 5 Days
- Description: Python programming fundamentals.

## Example Performance Review

- Technical Score: 85
- Communication Score: 80
- Teamwork Score: 90

Average Score:

(85 + 80 + 90) / 3 = 85

## CSV Report

The report is generated at:

```text
reports/employee_performance_report.csv
```

It contains employee names, departments, training programs,
enrollment dates, completion dates, assessment scores, and statuses.

## Data Storage

All records are stored locally using JSON files:

- employees.json
- trainings.json
- enrollments.json
- reviews.json

These files are automatically created when the application runs.

## Future Improvements

- Add administrator and employee login.
- Add a graphical interface using Tkinter.
- Generate PDF performance reports.
- Add attendance tracking.
- Add training certificates.
- Add department-wise performance charts.
- Integrate a MySQL database.
- Develop a Django web application.

## Learning Outcomes

This project demonstrates Python OOP, JSON file handling,
CSV export, data validation, exception handling, unique IDs,
and performance calculations.

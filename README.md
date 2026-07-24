# EIS Platform Engineer Screening Assignment

This project is a solution for the Euro International School (EIS) Platform Engineer Screening Assignment.

The application imports student marks from a CSV file, cleans the data, stores it in a relational database, provides REST APIs using Django REST Framework, applies mark corrections through an API, and includes a React frontend for viewing the data.

---

## Tech Stack

### Backend

- Python 3.x
- Django
- Django REST Framework
- SQLite (PostgreSQL compatible)

### Frontend

- React
- Vite
- Axios
- React Router

---

## Project Structure

```
eis-platform/
│
├── backend/
│   ├── config/
│   ├── school/
│   ├── manage.py
│   ├── students_marks.csv
│   ├── corrections.json
│   └── apply_corrections.py
│
└── frontend/
```

---

# Features

## Data Import

The CSV import performs the following cleaning operations:

- Removes duplicate records based on admission number and subject.
- Keeps the highest marks when duplicate records differ.
- Normalizes student names to Title Case.
- Removes extra spaces from names.
- Converts blank marks to NULL (Absent).
- Normalizes dates into YYYY-MM-DD format.
- Stores students and marks in separate relational tables.

---

## REST APIs

### Get All Students

```
GET /api/students/
```

Search students

```
GET /api/students/?search=an
```

Returns

- Admission Number
- Name
- Class
- Section
- Date of Birth
- Average Marks

---

### Student Details

```
GET /api/students/<admission_no>/
```

Returns

- Student details
- Subject-wise marks
- Total marks
- Average marks

Absent marks are returned as **null**.

---

### Summary

```
GET /api/summary/
```

Returns

- Subject averages
- Top student based on total marks

---

### Mark Corrections

```
POST /api/marks/corrections/
```

Sample Request

```json
{
  "admission_no": "EIS-1012",
  "subject": "Maths",
  "marks": 88
}
```

Validation

- Admission number must exist.
- Subject must be valid.
- Marks must be between 0 and 100.

---

# Setup

## Backend

Create virtual environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install django djangorestframework requests django-cors-headers
```

Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

Import CSV

```bash
python manage.py import_students students_marks.csv
```

Start server

```bash
python manage.py runserver
```

---

## Apply Corrections

Run

```bash
python apply_corrections.py
```

The script reads **corrections.json** and sends every correction to

```
POST /api/marks/corrections/
```

Valid records update the database.

Invalid records are rejected without modifying data.

---

## Frontend

Go to frontend

```bash
cd frontend
```

Install dependencies

```bash
npm install
```

Start application

```bash
npm run dev
```

---

# Frontend Features

- Students List
- Search by student name
- Student Detail page
- Summary page
- Displays "Absent" for missing marks

---

# Database Design

## Student

- admission_no
- name
- class
- section
- dob

## Mark

- student (Foreign Key)
- subject
- marks

Relationship

One Student → Many Marks

---

# Author

**Kusuma Adari**

import csv
from datetime import datetime
from django.core.management.base import BaseCommand
from school.models import Student, Mark

def normalize_date(date_string):

    formats = [
        "%d-%m-%Y",
        "%d-%b-%y",
        "%d-%b-%Y",
        "%Y-%m-%d",
        "%d/%m/%Y",
    ]

    for fmt in formats:
        try:
            return datetime.strptime(date_string, fmt).date()
        except ValueError:
            continue

    raise ValueError(f"Unknown date format: {date_string}")

class Command(BaseCommand):

    help = "Import students from CSV"

    def add_arguments(self, parser):
        parser.add_argument("csv_file", type=str)

    def handle(self, *args, **options):
        csv_file = options["csv_file"]
        Mark.objects.all().delete()
        Student.objects.all().delete()

        self.stdout.write(self.style.SUCCESS("Old data deleted"))

        
        with open(csv_file, "r", encoding="utf-8") as file:
         reader = csv.DictReader(file)
         duplicates_removed = 0

         for row in reader:
            admission_no = row["admission_no"]
            student_name = row["student_name"]
            student_name = " ".join(student_name.split()).title()
            class_name = row["class"]
            section = row["section"]
            dob = normalize_date(row["date_of_birth"])
            subject = row["subject"]
            marks = row["marks_obtained"]

            if marks == "":
                marks = None
            else:
                marks = int(marks)

            student, created = Student.objects.get_or_create(
    admission_no=admission_no,
    defaults={
        "name": student_name,
        "class_name": class_name,
        "section": section,
        "dob": dob,
    }
)
            mark_obj, created = Mark.objects.get_or_create(
    student=student,
    subject=subject,
    defaults={
        "marks": marks
    }
)
            if not created:
                duplicates_removed += 1
                if mark_obj.marks is None:
                    mark_obj.marks = marks
                elif marks is not None and marks > mark_obj.marks:
                    mark_obj.marks = marks

                mark_obj.save()
            print(student)
            print(created)
        self.stdout.write(
    self.style.SUCCESS(f"Duplicates removed: {duplicates_removed}")
)
            

        
from django.db import models


class Student(models.Model):
    admission_no = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    class_name = models.CharField(max_length=10)
    section = models.CharField(max_length=5)
    dob = models.DateField()

    def __str__(self):
        return f"{self.admission_no} - {self.name}"


SUBJECT_CHOICES = [
    ("Maths", "Maths"),
    ("Science", "Science"),
    ("English", "English"),
    ("Hindi", "Hindi"),
    ("Social Science", "Social Science"),
]


class Mark(models.Model):
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="marks",
    )

    subject = models.CharField(
        max_length=30,
        choices=SUBJECT_CHOICES,
    )

    marks = models.IntegerField(
        null=True,
        blank=True,
    )

    class Meta:
        unique_together = ("student", "subject")

    def __str__(self):
        return f"{self.student.admission_no} - {self.subject}"
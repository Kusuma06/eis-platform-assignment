from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from django.db.models import Avg, Sum
from .models import Student, Mark
from .serializers import (StudentSerializer,CorrectionSerializer,StudentDetailSerializer)

from rest_framework.generics import RetrieveAPIView

class StudentDetailView(RetrieveAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentDetailSerializer
    lookup_field = "admission_no"

class StudentListView(APIView):

    def get(self, request):

        students = Student.objects.all()

        search = request.GET.get("search")

        if search:
            students = students.filter(
                name__icontains=search
            )

        serializer = StudentSerializer(
            students,
            many=True
        )

        return Response(serializer.data)


class SummaryView(APIView):

    def get(self, request):

        subject_averages = {}

        subjects = [
            "Maths",
            "Science",
            "English",
            "Hindi",
            "Social Science",
        ]

        for subject in subjects:

            avg = Mark.objects.filter(
                subject=subject,
                marks__isnull=False
            ).aggregate(
                average=Avg("marks")
            )["average"]

            subject_averages[subject] = (
                round(avg, 1) if avg is not None else None
            )

        top_student = None
        highest_total = -1

        for student in Student.objects.all():

            total = student.marks.filter(
                marks__isnull=False
            ).aggregate(
                total=Sum("marks")
            )["total"] or 0

            if total > highest_total:
                highest_total = total
                top_student = {
                    "admission_no": student.admission_no,
                    "name": student.name,
                    "total": total,
                }

        return Response({
            "subject_averages": subject_averages,
            "top_student": top_student,
        })


class MarkCorrectionView(APIView):

    def post(self, request):

        serializer = CorrectionSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        data = serializer.validated_data
        student = Student.objects.filter(
    admission_no=data["admission_no"]
).first()
        if not student:
            return Response(
        {"error": "Invalid admission number"},
        status=status.HTTP_400_BAD_REQUEST,
    )

        mark = Mark.objects.filter(
    student=student,
    subject=data["subject"]
).first()

        if not mark:
            return Response(
        {"error": "Mark record not found"},
        status=status.HTTP_400_BAD_REQUEST,
    )

        mark.marks = data["marks"]
        mark.save()

        return Response(
    {
        "message": "Marks updated successfully"
    },
    status=status.HTTP_200_OK,
)
        
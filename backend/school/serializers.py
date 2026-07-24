from rest_framework import serializers
from .models import Student, Mark

class MarkSerializer(serializers.ModelSerializer):

    class Meta:
        model = Mark
        fields = [
            "subject",
            "marks"
        ]
class StudentDetailSerializer(serializers.ModelSerializer):

    marks = MarkSerializer(many=True, read_only=True)

    total = serializers.SerializerMethodField()

    average = serializers.SerializerMethodField()

    class Meta:
        model = Student
        fields = [
            "admission_no",
            "name",
            "class_name",
            "section",
            "dob",
            "marks",
            "total",
            "average",
        ]

    # <-- Add it here
    def get_total(self, obj):

        marks = obj.marks.exclude(marks=None)

        return sum(mark.marks for mark in marks)

    # <-- Then this
    def get_average(self, obj):

        marks = obj.marks.exclude(marks=None)

        if not marks.exists():
            return None

        total = sum(mark.marks for mark in marks)

        return round(total / marks.count(), 1)

    # <-- Finally this
    def to_representation(self, instance):

        data = super().to_representation(instance)

        data["class"] = data.pop("class_name")

        return data


class StudentSerializer(serializers.ModelSerializer):
    average = serializers.SerializerMethodField()
    class_field = serializers.CharField(source="class_name")

    class Meta:
        model = Student
        fields = [
            "admission_no",
            "name",
            "class_field",
            "section",
            "dob",
            "average",
        ]

    def get_average(self, obj):
        marks = obj.marks.exclude(marks=None)

        if not marks.exists():
            return None

        total = sum(mark.marks for mark in marks)
        return round(total / marks.count(), 1)

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data["class"] = data.pop("class_field")
        return data

class CorrectionSerializer(serializers.Serializer):

    admission_no = serializers.CharField()

    subject = serializers.ChoiceField(
        choices=[
            "Maths",
            "Science",
            "English",
            "Hindi",
            "Social Science",
        ]
    )

    marks = serializers.IntegerField(
        min_value=0,
        max_value=100,
    )

class StudentDetailSerializer(serializers.ModelSerializer):

    marks = MarkSerializer(many=True, read_only=True)
    total = serializers.SerializerMethodField()
    average = serializers.SerializerMethodField()

    class Meta:
        model = Student
        fields = [
            "admission_no",
            "name",
            "class_name",
            "section",
            "dob",
            "marks",
            "total",
            "average",
        ]

    def get_total(self, obj):
        marks = obj.marks.exclude(marks=None)
        return sum(mark.marks for mark in marks)

    def get_average(self, obj):
        marks = obj.marks.exclude(marks=None)

        if not marks.exists():
            return None

        total = sum(mark.marks for mark in marks)
        return round(total / marks.count(), 1)

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data["class"] = data.pop("class_name")
        return data
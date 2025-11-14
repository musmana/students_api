from rest_framework import serializers
from .models import Student, Course


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['id', 'name', 'description']


class StudentSerializer(serializers.ModelSerializer):
    # Accept course IDs when creating/updating students
    courses = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Course.objects.all()
    )

    # Show full course details when reading student data
    courses_detail = CourseSerializer(source='courses', many=True, read_only=True)

    class Meta:
        model = Student
        fields = ['id', 'name', 'courses', 'courses_detail']

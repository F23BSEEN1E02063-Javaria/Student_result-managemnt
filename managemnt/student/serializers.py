from rest_framework import serializers
from .models import *

class StudentSerializer(serializers.ModelSerializer):
    username = serializers.SerializerMethodField()
    class Meta:
        model = Student
        fields = ["id", "roll_no", "student_class", "username"]

    def get_username(self, obj):
        return obj.user.username


class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = '__all__'


class ResultSerializer(serializers.ModelSerializer):
    grade = serializers.SerializerMethodField()
    class Meta:
        model = Result
        fields = '__all__'

    def get_grade(self, obj):
        if obj.marks >= 90:
            return "A+"
        elif obj.marks >= 80:
            return "A"
        elif obj.marks >= 70:
            return "B"
        elif obj.marks >= 50:
            return "C"
        else:
            return "F"
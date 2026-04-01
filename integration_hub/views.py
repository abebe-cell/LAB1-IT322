from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Student

class StudentFullData(APIView):
    def get(self, request, student_id):
        try:
            student = Student.objects.get(student_id=student_id)
            data = {
                "student_id": student.student_id,
                "name": student.name,
                "course": student.course,
                "email": student.email,
            }
            return Response(data)
        except Student.DoesNotExist:
            return Response({"error": "Student not found"}, status=404)
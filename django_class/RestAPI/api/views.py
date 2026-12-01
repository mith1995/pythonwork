from api.models import Student
from api.serializers import StudentSerializer
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response

class Student(APIView):

    def get(self, request, id = None):
        try:
            if id is not None:
                student = Student.objects.get(id = id)
                serializer = StudentSerializer(student)
                return Response({"student": serializer.data})
            students = Student.objects.all()
            serializer = StudentSerializer(students)
            return Response({"students": serializer.data})
        except Exception as e:
            return Response({"error": e})

    def post(self, request):
        try:
            serializer = StudentSerializer(data=request.data)
            if not serializer.is_valid():
                return Response({"error": serializer.errors, "message": "Something went wrong"}, status=status.HTTP_400_BAD_REQUEST)
            else:
                serializer.save()
                return Response({"message": "Student Created"}, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({"error": e})

    def put(self, request, id):
        try:
            stu = Student.objects.get(pk=id)
            serializer = StudentSerializer(stu, data=request.data)
            if not serializer.is_valid():
                return Response({"error": serializer.errors, "message": "Something went wrong"}, status=status.HTTP_400_BAD_REQUEST)
            else:
                serializer.save()
                return Response({"message": "Student Updated"}, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({"error": e})

    def patch(self, request, id):
        try:
            stu = Student.objects.get(pk=id)
            serializer = StudentSerializer(stu, data=request.data, partial=True)
            if not serializer.is_valid():
                return Response({"error": serializer.errors, "message": "Something went wrong"}, status=status.HTTP_400_BAD_REQUEST)
            else:
                serializer.save()
                return Response({"message": "Student Updated"}, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({"error": e})

    def delete(self, request, id):
        try:
            stu = Student.objects.get(pk=id)
            stu.delete()
            return Response({"message": "Student Deleted"}, status=status.HTTP_204_CREATED)
        except Exception as e:
            return Response({"error": e})
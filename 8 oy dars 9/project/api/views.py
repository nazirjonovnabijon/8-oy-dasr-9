from rest_framework.views import APIView
from rest_framework.request import Request 
from rest_framework.response import Response 
from rest_framework.generics import get_object_or_404 , ListCreateAPIView , RetrieveUpdateDestroyAPIView 
from rest_framework import status 
from django.forms.models import model_to_dict
from rest_framework import permissions
from rest_framework.viewsets import ModelViewSet

from .permissions import MyIsAuthenticatedorReadOnly , MyIsOwner
from .models import Course,  Student  , Comment
from .serializer import Courseserializer , StudentSerializer , CommentSerializer


class CourseViewsetApi(ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = Courseserializer
    permission_classes = [MyIsAuthenticatedorReadOnly]


class StudentViewsetApi(ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [MyIsAuthenticatedorReadOnly]


class CommentViewsetApi(ModelViewSet):
    serializer_class = StudentSerializer
    permission_classes = [MyIsOwner]

    def get_queryset(self):
        return Comment.objects.filter(student_id = self.kwargs.get('student_id'))
    
    def perform_create(self, serializer):
        student = get_object_or_404(Student , pk = self.kwargs.get('student_id'))
        serializer.validated_data['owner'] = self.request.user
        serializer.validated_data['student'] = student
        serializer.save()
        return serializer
    

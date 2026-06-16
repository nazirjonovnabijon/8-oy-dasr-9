from rest_framework import serializers
from .models import Course , Student , Comment

class StudentForCourse(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ['full_name' , 'age' , 'image']

class Courseserializer(serializers.ModelSerializer):
    
    students = serializers.StringRelatedField()
    students_id = serializers.PrimaryKeyRelatedField(many =  True , read_only = True)
    students_link = serializers.HyperlinkedRelatedField(many=True , read_only = True , view_name = 'student-detail')
    students_slug = serializers.SlugRelatedField(many=True , read_only = True , slug_field = 'full_name')

    url = serializers.HyperlinkedIdentityField(view_name = 'course-detail')

    students_nested = StudentForCourse(many = True,  source='students')


    class Meta:
        model = Course
        fields = "__all__"

    def create(self , validated_data):
        students = validated_data.pop('students')
        course = Course.objects.create(**validated_data)
        for student in students :
            Student.objects.create(course = course , **student)
        return course


class CourseForStudent(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['name']



class StudentSerializer(serializers.ModelSerializer):

    course = serializers.StringRelatedField(read_only=True)                         
    course_ids = serializers.PrimaryKeyRelatedField(source='course', read_only=True)
    course_urls = serializers.HyperlinkedRelatedField(source='course', read_only=True, view_name='course-detail')  
    course_slug = serializers.SlugRelatedField(source='course', read_only=True, slug_field='name')        

    url = serializers.HyperlinkedIdentityField(view_name='student-detail')
    
    courses_nested = CourseForStudent(source = 'course')
    
    class Meta : 
    
        model = Student
        fields = '__all__'

    def create(self, validated_data):
        courses = validated_data.pop('course')
        course = Course.objects.get_or_create(**course)[0]
        students = Student.objects.create(**validated_data)
        return students
    
class CommentSerializer(serializers.ModelSerializer):

    class Meta :
        model = Comment
        fields = ['id' , 'text']
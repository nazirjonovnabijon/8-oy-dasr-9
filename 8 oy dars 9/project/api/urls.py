from django.urls import path , include
from .views import CourseViewsetApi , StudentViewsetApi , CommentViewsetApi
from rest_framework.routers import SimpleRouter , DefaultRouter

router = DefaultRouter()
router.register('courses' , CourseViewsetApi)
router.register('students' , StudentViewsetApi)

urlpatterns = [
    path('students/<int:pk>/comments/' ,
        CommentViewsetApi.as_view({'get' : 'list' , 'post' : 'create'}) , name='comment-list'),
    
    path('students/<int:pk>/comments/<int:comment_id>/' ,
        CommentViewsetApi.as_view({'get' : 'retrieve' , 'put' : 'update' , 'patch' : 'partial_update' , 'delete':'destroy'}) , name='comment-detail'),

    path(''  , include(router.urls))
]


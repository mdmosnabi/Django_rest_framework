from django.urls import path ,include
from rest_framework.routers import DefaultRouter
from . import views ,API_view ,API_view_class ,viewsets
from .generic import Get_student_data ,Mixins_student

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

route = DefaultRouter()
route.register(r'students',viewsets.API_Student_MVS,basename='student')

urlpatterns = [
    path('', views.home),

    # json response
    path('json/student_json',views.student_json),

    path('json/api/student',API_view.API_Student),
    # path('json/api/student/<int:id>',API_view.API_student_id),

    path('json/api/student',API_view_class.API_Student_CB.as_view()),
    # path('json/api/student/<int:id>',API_view_class.API_Student_CB.as_view()),
    # path('api/',include(route.urls)),
    # path('api/generic/<int:pk>/',Get_student_data.as_view()),
    # path('api/generic/',Mixins_student.as_view()),
    # path('api/generic/<int:pk>/',Mixins_student.as_view()),

    path('image/',API_view_class.Image_API.as_view()),
    path('custom_api/',API_view_class.custom_api.as_view()),
    
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

]
from django.urls import path
from . import views

urlpatterns = [
    path('student/<str:student_id>/', views.StudentFullData.as_view()),
]
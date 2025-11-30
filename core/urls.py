from django.urls import path
from .views import (
    CourseListView, CourseDetailView, CourseCreateView,
    TrainerListView, TrainerDetailView, TrainerCreateView,
    AnnouncementListView, AnnouncementDetailView, AnnouncementCreateView
)

urlpatterns = [
    # Courses
    path('courses/', CourseListView.as_view(), name='course_list'),
    path('courses/<int:pk>/', CourseDetailView.as_view(), name='course_detail'),
    path('courses/create/', CourseCreateView.as_view(), name='course_create'),

    # Trainers
    path('trainers/', TrainerListView.as_view(), name='trainer_list'),
    path('trainers/<int:pk>/', TrainerDetailView.as_view(), name='trainer_detail'),
    path('trainers/create/', TrainerCreateView.as_view(), name='trainer_create'),

    # Announcements
    path('announcements/', AnnouncementListView.as_view(), name='announcement_list'),
    path('announcements/<int:pk>/', AnnouncementDetailView.as_view(), name='announcement_detail'),
    path('announcements/create/', AnnouncementCreateView.as_view(), name='announcement_create'),
]

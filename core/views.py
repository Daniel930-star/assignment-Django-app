from django.shortcuts import render

# Create your views here.
from django.views.generic import ListView, DetailView, CreateView
from django.urls import reverse_lazy
from .models import Course, Trainer, Announcement

# Courses
class CourseListView(ListView):
    model = Course
    template_name = "core/course_list.html"

class CourseDetailView(DetailView):
    model = Course
    template_name = "core/course_detail.html"

class CourseCreateView(CreateView):
    model = Course
    fields = ['title', 'description', 'duration']
    template_name = "core/course_form.html"
    success_url = reverse_lazy('course_list')

# Trainers
class TrainerListView(ListView):
    model = Trainer
    template_name = "core/trainer_list.html"

class TrainerDetailView(DetailView):
    model = Trainer
    template_name = "core/trainer_detail.html"

class TrainerCreateView(CreateView):
    model = Trainer
    fields = ['name', 'bio', 'experience_years']
    template_name = "core/trainer_form.html"
    success_url = reverse_lazy('trainer_list')

# Announcements
class AnnouncementListView(ListView):
    model = Announcement
    template_name = "core/announcement_list.html"

class AnnouncementDetailView(DetailView):
    model = Announcement
    template_name = "core/announcement_detail.html"

class AnnouncementCreateView(CreateView):
    model = Announcement
    fields = ['title', 'message']
    template_name = "core/announcement_form.html"
    success_url = reverse_lazy('announcement_list')

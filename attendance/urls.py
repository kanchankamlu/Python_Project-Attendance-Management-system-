from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("login/", views.login_view, name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("mark/<int:student_id>/", views.mark_attendance, name="mark_attendance"),
    path("report/", views.report, name="report"),
]

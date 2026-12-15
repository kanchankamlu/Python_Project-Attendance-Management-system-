from django.contrib import admin
from .models import Student, Attendance

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("roll_number", "user", "course", "semester")
    search_fields = ("roll_number", "user__username", "user__first_name", "user__last_name")

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ("student", "date", "status", "marked_by")
    list_filter = ("date", "status")
    search_fields = ("student__roll_number", "student__user__username")

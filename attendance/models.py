from django.conf import settings
from django.db import models
from django.utils import timezone

class Student(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="student_profile")
    roll_number = models.CharField(max_length=30, unique=True)
    course = models.CharField(max_length=100, default="MCA")
    semester = models.CharField(max_length=30, default="Semester 1")

    def __str__(self):
        return f"{self.roll_number} - {self.user.get_full_name() or self.user.username}"

class Attendance(models.Model):
    PRESENT = "Present"
    ABSENT = "Absent"
    STATUS_CHOICES = [(PRESENT, "Present"), (ABSENT, "Absent")]

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="attendance_records")
    date = models.DateField(default=timezone.localdate)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)
    marked_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        ordering = ["-date", "student__roll_number"]
        constraints = [
            models.UniqueConstraint(fields=["student", "date"], name="unique_student_attendance_per_day")
        ]

    def __str__(self):
        return f"{self.student} - {self.date} - {self.status}"

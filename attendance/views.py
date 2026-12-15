from datetime import date
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.forms import AuthenticationForm
from django.db.models import Count, Q
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .models import Student, Attendance

def login_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        return redirect("dashboard")
    return render(request, "registration/login.html", {"form": form})

def staff_required(view_func):
    return user_passes_test(lambda u: u.is_authenticated and u.is_staff)(view_func)

@login_required
def dashboard(request):
    if request.user.is_staff:
        students = Student.objects.select_related("user").all()
        today = timezone.localdate()
        todays = Attendance.objects.filter(date=today)
        context = {
            "students": students,
            "student_count": students.count(),
            "present_count": todays.filter(status=Attendance.PRESENT).count(),
            "absent_count": todays.filter(status=Attendance.ABSENT).count(),
            "today": today,
        }
        return render(request, "attendance/admin_dashboard.html", context)
    try:
        student = request.user.student_profile
    except Student.DoesNotExist:
        return render(request, "attendance/no_profile.html")
    records = student.attendance_records.all()
    total = records.count()
    present = records.filter(status=Attendance.PRESENT).count()
    percentage = round((present / total) * 100, 1) if total else 0
    return render(request, "attendance/student_dashboard.html", {
        "student": student, "records": records[:10], "total": total,
        "present": present, "percentage": percentage,
    })

@staff_required
def mark_attendance(request, student_id):
    student = get_object_or_404(Student, pk=student_id)
    if request.method == "POST":
        raw_date = request.POST.get("date", "")
        status = request.POST.get("status", "")
        try:
            selected_date = date.fromisoformat(raw_date)
        except ValueError:
            messages.error(request, "Please select a valid date.")
            return redirect("dashboard")
        if status not in [Attendance.PRESENT, Attendance.ABSENT]:
            messages.error(request, "Please select Present or Absent.")
            return redirect("dashboard")
        Attendance.objects.update_or_create(
            student=student, date=selected_date,
            defaults={"status": status, "marked_by": request.user}
        )
        messages.success(request, f"Attendance saved for {student}.")
    return redirect("dashboard")

@staff_required
def report(request):
    selected_date = request.GET.get("date") or timezone.localdate().isoformat()
    records = Attendance.objects.select_related("student", "student__user").filter(date=selected_date)
    return render(request, "attendance/report.html", {"records": records, "selected_date": selected_date})

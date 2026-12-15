# Cloud-Based Student Attendance Management System

A beginner-friendly MCA mini project using Python, Django, SQLite locally, and optional AWS EC2, RDS MySQL and S3.

## Features
- Admin/teacher login and dashboard
- Student login and personal attendance view
- Add student accounts through Django Admin
- Mark daily attendance as Present or Absent
- Prevent duplicate attendance for the same student and date
- Daily attendance report
- Optional AWS RDS MySQL and S3 configuration

## 1. Requirements
- Python 3.10 or newer
- VS Code (recommended)
- Internet connection to install Python packages

## 2. Run on Windows
Open Command Prompt or the VS Code terminal in this project folder.

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python manage.py makemigrations attendance
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open:
- Application: http://127.0.0.1:8000/
- Admin panel: http://127.0.0.1:8000/admin/

Log in to `/admin/` using the superuser account you created.

## 3. Add student accounts
1. Open the Django Admin panel.
2. Under **Users**, choose Add and create a student username and password. Fill in first name and last name.
3. Under **Students**, choose Add.
4. Select the user you just created, enter a unique roll number, course and semester.
5. Save. The student can now log in from the main login page.

For the teacher/admin dashboard, use the superuser account. Django superusers have staff access.

## 4. Mark attendance
1. Log in using the superuser account.
2. The dashboard lists students.
3. Choose a date and Present/Absent for each student.
4. Click Save.
5. Open Attendance Report to view records for a selected date.

## 5. AWS deployment overview
Do the local version first. AWS is optional for the initial college demonstration and may incur charges.

### EC2 (host Django)
1. Create an Ubuntu EC2 instance.
2. Configure its security group to allow SSH (port 22) only from your IP and HTTP (port 80) from the internet. For a temporary test, port 8000 can be opened only to your IP.
3. Connect using SSH and install Python, pip and Git.
4. Copy/clone this project to the EC2 instance.
5. Create a virtual environment, install requirements, set a strong `SECRET_KEY`, `DEBUG=False`, and `ALLOWED_HOSTS` to your EC2 public DNS or domain.
6. Run migrations and collect static files:
   `python manage.py migrate`
   `python manage.py collectstatic`
7. For a demonstration, run `python manage.py runserver 0.0.0.0:8000` and visit `http://EC2-PUBLIC-IP:8000/`. Do not use Django's development server for production. For production, use Gunicorn behind Nginx and HTTPS.

### RDS MySQL (optional)
1. Create an RDS MySQL database in the same AWS region/VPC as EC2.
2. Set the RDS security group inbound rule for MySQL port 3306 with source set to the EC2 security group (not 0.0.0.0/0).
3. Copy the RDS endpoint and database credentials.
4. Edit `.env` on EC2:
   `DB_ENGINE=mysql`
   `DB_NAME=attendance_db`
   `DB_USER=your-db-user`
   `DB_PASSWORD=your-db-password`
   `DB_HOST=your-rds-endpoint`
   `DB_PORT=3306`
5. Create the database in RDS, then run `python manage.py migrate`.

### S3 (optional)
The project includes optional `django-storages` configuration. Create a private S3 bucket and configure an EC2 IAM role with only the required bucket permissions. Set `USE_S3=True`, `AWS_STORAGE_BUCKET_NAME` and `AWS_S3_REGION_NAME` in `.env`. Prefer an IAM role over putting long-lived AWS access keys in the project. Configure bucket permissions and static/media storage carefully before enabling this in production.

## Important security notes
- Never upload your `.env` file or AWS credentials to GitHub.
- Do not expose RDS publicly; allow database access only from the EC2 security group.
- Set `DEBUG=False` and a strong secret key for deployment.
- Use HTTPS and a production WSGI server such as Gunicorn with Nginx for real users.
- AWS resources can cost money. Review the AWS Pricing Calculator and billing alerts before creating resources, and delete resources when finished.

## Troubleshooting
- `python is not recognized`: install Python and enable “Add Python to PATH”, then reopen terminal.
- `No module named django`: activate the virtual environment and run `pip install -r requirements.txt`.
- `no such table`: run `python manage.py makemigrations attendance` and `python manage.py migrate`.
- Cannot log in: confirm the account exists and password is correct. Use `/admin/` to manage users.
- Student cannot see dashboard: make sure a Student profile is linked to that user's account in Django Admin.

# CampusFix – Campus Complaint Management System

CampusFix is a web-based Campus Complaint Management System developed using Python and Django.

It provides students with a platform to submit campus-related complaints, track complaint status, and provide feedback. Administrators can manage complaints, update their status, monitor activities, and view dashboard analytics.

**Live Website:** https://campusfix-ymg7.onrender.com

## Features

- **Student Registration and Login:** Secure student account creation and authentication.
- **Complaint Submission:** Submit campus-related complaints with descriptions, categories, locations, and images.
- **Complaint Tracking:** View submitted complaints and monitor their status.
- **Admin Dashboard:** View complaint statistics and manage complaints.
- **Complaint Management:** Update complaint status and provide administrative remarks.
- **Email Notifications:** Send email notifications using the Brevo API.
- **Feedback System:** Allow students to submit feedback.
- **Dashboard Analytics:** Display complaint statistics and resolution information.
- **Profile Management:** Update student profile information.
- **Password Reset:** Support password-reset functionality.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web application framework |
| HTML | Webpage structure |
| CSS | Webpage styling |
| SQLite / PostgreSQL | Database management |
| Pillow | Image handling |
| Brevo API | Email notifications |
| Git & GitHub | Version control |
| Render | Application deployment |

## Project Screenshots

### Student Login
![Student Login](screenshots/scstulogin.png)

### Student Dashboard
![Student Dashboard](screenshots/student-dashboard.png)

### Complaint Submission
![Complaint Submission](screenshots/complaint-submission.png)

### View Complaints
![View Complaints](screenshots/view-complaints.png)

### Admin Dashboard
![Admin Dashboard](screenshots/admin-dashboard.png)

### Admin Complaint Management
![Admin Complaints](screenshots/admin-complaints.png)

### Student Feedback
![Student Feedback](screenshots/student-feedback.png)

## Project Structure

```text
CampusFix/
├── screenshots/
├── campusfix/
│   ├── accounts/
│   ├── complaints/
│   ├── dashboard/
│   ├── campusfix/
│   └── manage.py
├── create_admin.py
├── build.sh
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/chaitanyaagatamudi733-ship-it/CampusFix.git
```

### 2. Navigate to the project folder

```bash
cd CampusFix
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Navigate to the Django application folder

```bash
cd campusfix
```

### 7. Configure environment variables

Configure the required environment variables, including Django's secret key, debug setting, allowed hosts, database configuration, and email API key.

Never upload actual credentials or secret keys to GitHub.

### 8. Apply migrations

```bash
python manage.py migrate
```

### 9. Start the development server

```bash
python manage.py runserver
```

Open:

http://127.0.0.1:8000/

## Deployment

CampusFix is deployed using Render.

Live Website: https://campusfix-ymg7.onrender.com

## Future Enhancements

- Advanced complaint reporting.
- Improved automated testing.
- Additional analytics and reporting features.
- Further improvements to user experience and security.

## Author

**Chaitanya Agatamudi**

- GitHub: https://github.com/chaitanyaagatamudi733-ship-it

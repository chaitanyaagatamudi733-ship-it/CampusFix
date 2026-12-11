# CampusFix – Campus Complaint Management System

CampusFix is a web-based Campus Complaint Management System developed using Python and Django.

The platform provides students with a simple way to submit complaints, track their complaint status, and provide feedback. Administrators can manage complaints, monitor submissions, and maintain campus services efficiently.

## Features

- **Student Portal:** Students can access the complaint management system.
- **Complaint Submission:** Students can submit campus-related complaints.
- **Complaint Tracking:** Students can monitor the status of submitted complaints.
- **Feedback System:** Students can provide feedback.
- **Admin Dashboard:** Administrators can manage complaints and monitor activities.
- **Complaint Management:** Admins can review and manage student complaints.
- **Dashboard Analytics:** Provides an overview of complaint-related information.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web application framework |
| HTML | Webpage structure |
| CSS | Webpage styling |
| SQLite | Database management |
| Git & GitHub | Version control and project hosting |

## Screenshots

### Student Login Page
![Student Login Page](screenshots/scstulogin.png)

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
│
├── .gitignore
├── README.md
├── requirements.txt
├── screenshots/
│   ├── scstulogin.png
│   ├── student-dashboard.png
│   ├── complaint-submission.png
│   ├── view-complaints.png
│   ├── admin-dashboard.png
│   ├── admin-complaints.png
│   └── student-feedback.png
│
└── campusfix/
    ├── manage.py
    │
    ├── accounts/
    │   └── Student account management
    │
    ├── complaints/
    │   └── Complaint handling
    │
    ├── dashboard/
    │   └── Dashboard and analytics
    │
    └── campusfix/
        └── Django project configuration
```

## Installation and Setup

Follow these steps to run CampusFix locally.

### 1. Clone the repository

```bash
git clone https://github.com/chaitanyaagatamudi733-ship-it/CampusFix.git
```

### 2. Navigate to the project directory

```bash
cd CampusFix
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows:**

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

### 7. Apply database migrations

```bash
python manage.py migrate
```

### 8. Start the development server

```bash
python manage.py runserver
```

Open your browser and visit:

http://127.0.0.1:8000/login/

## Future Enhancements

- Email notifications for complaint status updates.
- Improved dashboard analytics and reporting.
- Additional features to enhance the student experience.
- Deployment for wider accessibility.

## Author

**Chaitanya Agatamudi**

- GitHub: [chaitanyaagatamudi733-ship-it](https://github.com/chaitanyaagatamudi733-ship-it)
- LinkedIn: [Chaitanya Agatamudi](https://www.linkedin.com/in/chaitanya-agatamudi-6b0793321/)

---

If you find this project useful, consider giving the repository a star!
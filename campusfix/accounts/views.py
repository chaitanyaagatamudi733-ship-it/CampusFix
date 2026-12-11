
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.core.mail import send_mail
from django.db.models import Avg, Count
from django.db.models.functions import TruncMonth
from django.utils import timezone
from datetime import timedelta

from .models import StudentProfile
from complaints.models import Complaint, ComplaintFeedback


def register(request):
    error = ""
    success = ""

    if request.method == "POST":
        name = request.POST.get('name', '').strip()
        regd_no = request.POST.get('regd_no', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if not all([name, regd_no, email, password, confirm_password]):
            error = "Please fill in all fields."

        elif password != confirm_password:
            error = "Passwords do not match."

        elif User.objects.filter(username=regd_no).exists():
            error = "Registration number already exists."

        elif StudentProfile.objects.filter(regd_no=regd_no).exists():
            error = "Registration number already exists."

        else:
            user = User.objects.create_user(
                username=regd_no,
                email=email,
                password=password,
                first_name=name
            )

            StudentProfile.objects.create(
                user=user,
                regd_no=regd_no
            )

            success = "Registration successful!"

    return render(request, 'accounts/register.html', {
        'error': error,
        'success': success
    })


def login_view(request):
    error = ""

    if request.method == "POST":
        regd_no = request.POST.get('regd_no')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=regd_no,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            error = "Invalid registration number or password."

    return render(request, 'accounts/login.html', {
        'error': error
    })


@login_required(login_url='/login/')
def dashboard(request):
    return render(request, 'accounts/dashboard.html')


@login_required(login_url='/login/')
def raise_complaint(request):

    error = ""

    if request.method == "POST":

        category = request.POST.get('category', '').strip()
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        location = request.POST.get('location', '').strip()
        image = request.FILES.get('image')

        valid_categories = [
            'Electrical',
            'Water',
            'Furniture',
            'Cleanliness',
            'Internet',
            'Other'
        ]

        if not category or category not in valid_categories:
            error = "Please select a valid complaint category."

        elif not title:
            error = "Complaint title cannot be empty."

        elif not description:
            error = "Complaint description cannot be empty."

        elif not location:
            error = "Complaint location cannot be empty."

        elif len(title) > 200:
            error = "Complaint title cannot exceed 200 characters."

        elif len(location) > 200:
            error = "Complaint location cannot exceed 200 characters."

        elif image and image.size > 5 * 1024 * 1024:
            error = "Image size must be less than 5 MB."

        elif image and image.content_type not in [
            'image/jpeg',
            'image/png',
            'image/webp'
        ]:
            error = "Only JPG, PNG and WEBP images are allowed."

        else:

            Complaint.objects.create(
                student=request.user,
                category=category,
                title=title,
                description=description,
                location=location,
                image=image
            )

            messages.success(
                request,
                "Your complaint has been submitted successfully!"
            )

            return redirect('dashboard')

    return render(request, 'accounts/complaint.html', {
        'error': error
    })


@login_required(login_url='/login/')
def my_complaints(request):
    complaints = Complaint.objects.filter(
        student=request.user
    ).order_by('-created_at')

    return render(request, 'accounts/my_complaints.html', {
        'complaints': complaints
    })


@login_required(login_url='/login/')
def complaint_status(request):
    complaints = Complaint.objects.filter(
        student=request.user
    ).order_by('-created_at')

    return render(request, 'accounts/complaint_status.html', {
        'complaints': complaints,
        'username': request.user.username,
        'total': complaints.count()
    })


@staff_member_required(login_url='/admin/login/')
def admin_dashboard(request):

    total_complaints = Complaint.objects.count()

    pending_complaints = Complaint.objects.filter(
        status='Pending'
    ).count()

    progress_complaints = Complaint.objects.filter(
        status='In Progress'
    ).count()

    resolved_complaints = Complaint.objects.filter(
        status='Resolved'
    ).count()

    complaints = Complaint.objects.all().order_by('-created_at')

    return render(request, 'accounts/admin_dashboard.html', {
        'total_complaints': total_complaints,
        'pending_complaints': pending_complaints,
        'progress_complaints': progress_complaints,
        'resolved_complaints': resolved_complaints,
        'complaints': complaints
    })


@staff_member_required(login_url='/admin/login/')
def manage_complaint(request, complaint_id):

    complaint = get_object_or_404(
        Complaint,
        id=complaint_id
    )

    if request.method == "POST":

        status = request.POST.get('status')
        admin_remarks = request.POST.get('admin_remarks')

        if status in ['Pending', 'In Progress', 'Resolved']:

            old_status = complaint.status
            old_remarks = complaint.admin_remarks

            complaint.status = status
            complaint.admin_remarks = admin_remarks
            complaint.save()

            if (
                old_status != status
                or old_remarks != admin_remarks
            ):

                student_email = complaint.student.email

                if student_email:

                    email_sent = send_mail(
                        subject="CampusFix - Complaint Status Updated",
                        message=f"""
Hello {complaint.student.first_name},

Your complaint has been updated.

Complaint Title: {complaint.title}

Current Status: {complaint.status}

Admin Response:
{complaint.admin_remarks or 'No remarks provided.'}

Please log in to CampusFix to check your complaint details.

Thank you,
CampusFix Team
""",
                        from_email=None,
                        recipient_list=[student_email],
                        fail_silently=True
                    )

                    if email_sent:
                        messages.success(
                            request,
                            "Complaint updated and email notification sent successfully!"
                        )
                    else:
                        messages.warning(
                            request,
                            "Complaint updated, but email could not be sent."
                        )

                else:
                    messages.warning(
                        request,
                        "Complaint updated, but student email is not available."
                    )

            else:
                messages.success(
                    request,
                    "Complaint updated successfully!"
                )

            return redirect('admin_dashboard')

    return render(request, 'accounts/manage_complaint.html', {
        'complaint': complaint
    })


def admin_logout(request):
    logout(request)
    return redirect('login')


@login_required(login_url='/login/')
def student_logout(request):
    logout(request)
    return redirect('login')


@login_required(login_url='/login/')
def edit_profile(request):

    if request.method == "POST":

        name = request.POST.get('name')
        email = request.POST.get('email')

        request.user.first_name = name
        request.user.email = email

        request.user.save()

        messages.success(request, "Profile updated successfully!")

        return redirect('dashboard')

    return render(request, 'accounts/edit_profile.html')


@staff_member_required(login_url='/admin/login/')
def admin_feedback(request):

    feedbacks = ComplaintFeedback.objects.select_related(
        'complaint',
        'student'
    ).order_by('-created_at')

    total_feedback = feedbacks.count()

    average_rating = feedbacks.aggregate(
        average=Avg('rating')
    )['average'] or 0

    rating_counts = {
        rating: feedbacks.filter(rating=rating).count()
        for rating in range(1, 6)
    }

    return render(request, 'accounts/admin_feedback.html', {
        'feedbacks': feedbacks,
        'total_feedback': total_feedback,
        'average_rating': round(average_rating, 1),
        'rating_counts': rating_counts
    })


@staff_member_required(login_url='/admin/login/')
def admin_analytics(request):

    total_complaints = Complaint.objects.count()

    pending = Complaint.objects.filter(status='Pending').count()
    in_progress = Complaint.objects.filter(status='In Progress').count()
    resolved = Complaint.objects.filter(status='Resolved').count()

    if total_complaints > 0:
        resolution_rate = round(
            (resolved / total_complaints) * 100, 1
        )
    else:
        resolution_rate = 0

    category_data = list(
        Complaint.objects.values('category')
        .annotate(total=Count('id'))
        .order_by('category')
    )

    today = timezone.localdate()
    start_date = today.replace(day=1) - timedelta(days=365)

    monthly_data = list(
        Complaint.objects.filter(created_at__date__gte=start_date)
        .annotate(month=TruncMonth('created_at'))
        .values('month')
        .annotate(total=Count('id'))
        .order_by('month')
    )

    feedback_stats = ComplaintFeedback.objects.aggregate(
        average=Avg('rating')
    )

    average_rating = feedback_stats['average'] or 0

    return render(request, 'accounts/admin_analytics.html', {
        'total_complaints': total_complaints,
        'pending': pending,
        'in_progress': in_progress,
        'resolved': resolved,
        'resolution_rate': resolution_rate,
        'category_data': category_data,
        'monthly_data': monthly_data,
        'average_rating': round(average_rating, 1),
        'total_feedback': ComplaintFeedback.objects.count(),
    })
def home(request):
    return render(request, 'accounts/home.html')
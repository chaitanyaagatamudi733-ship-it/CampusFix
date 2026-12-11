
from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('complaint/', views.raise_complaint, name='raise_complaint'),
    path('my-complaints/', views.my_complaints, name='my_complaints'),
    path('complaint-status/', views.complaint_status, name='complaint_status'),

    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),

    path(
        'manage-complaint/<int:complaint_id>/',
        views.manage_complaint,
        name='manage_complaint'
    ),

    path(
        'admin-feedback/',
        views.admin_feedback,
        name='admin_feedback'
    ),

    path(
        'admin-analytics/',
        views.admin_analytics,
        name='admin_analytics'
    ),

    path('admin-logout/', views.admin_logout, name='admin_logout'),
    path('student-logout/', views.student_logout, name='student_logout'),
    path('edit-profile/', views.edit_profile, name='edit_profile'),

    # Forgot Password
    path(
        'forgot-password/',
        auth_views.PasswordResetView.as_view(
            template_name='accounts/password_reset.html'
        ),
        name='password_reset'
    ),

    path(
        'password-reset/done/',
        auth_views.PasswordResetDoneView.as_view(
            template_name='accounts/password_reset_done.html'
        ),
        name='password_reset_done'
    ),

    path(
        'reset/<uidb64>/<token>/',
        auth_views.PasswordResetConfirmView.as_view(
            template_name='accounts/password_reset_confirm.html'
        ),
        name='password_reset_confirm'
    ),

    path(
        'reset/complete/',
        auth_views.PasswordResetCompleteView.as_view(
            template_name='accounts/password_reset_complete.html'
        ),
        name='password_reset_complete'
    ),
]

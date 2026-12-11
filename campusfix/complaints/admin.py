
from django.contrib import admin, messages
from django.utils.html import format_html
from django.core.mail import send_mail
from .models import Complaint, ComplaintFeedback
from accounts.models import StudentProfile


@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'student_name',
        'registration_number',
        'category',
        'location',
        'status',
        'created_at'
    )

    list_filter = ('status', 'category', 'created_at')

    search_fields = (
        'title',
        'student__username',
        'student__first_name',
        'student__studentprofile__regd_no',
        'location'
    )

    fields = (
        'student',
        'title',
        'category',
        'description',
        'location',
        'image',
        'display_image',
        'status',
        'admin_remarks',
        'created_at'
    )

    readonly_fields = ('created_at', 'display_image')

    @admin.display(description='Uploaded Image')
    def display_image(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="300" style="border-radius: 8px;" />',
                obj.image.url
            )
        return "No image uploaded"

    @admin.display(description='Student Name')
    def student_name(self, obj):
        return obj.student.get_full_name() or obj.student.username

    @admin.display(description='Registration Number')
    def registration_number(self, obj):
        try:
            return obj.student.studentprofile.regd_no
        except StudentProfile.DoesNotExist:
            return '-'

    def save_model(self, request, obj, form, change):

        old_status = None
        old_remarks = None

        if change and obj.pk:
            old_complaint = Complaint.objects.get(pk=obj.pk)
            old_status = old_complaint.status
            old_remarks = old_complaint.admin_remarks

        super().save_model(request, obj, form, change)

        if change and (
            old_status != obj.status
            or old_remarks != obj.admin_remarks
        ):

            student_email = obj.student.email

            if not student_email:
                self.message_user(
                    request,
                    "Complaint saved, but the student has no email address.",
                    level=messages.WARNING
                )
                return

            subject = "CampusFix - Complaint Status Updated"

            message = f"""
Hello {obj.student.first_name},

Your complaint has been updated.

Complaint Title: {obj.title}

Current Status: {obj.status}

Admin Response:
{obj.admin_remarks or "No remarks provided."}

Thank you for using CampusFix.

Regards,
CampusFix Team
"""

            try:
                sent = send_mail(
                    subject,
                    message,
                    None,
                    [student_email],
                    fail_silently=False
                )

                if sent:
                    self.message_user(
                        request,
                        f"Complaint saved and notification email sent to {student_email}.",
                        level=messages.SUCCESS
                    )
                else:
                    self.message_user(
                        request,
                        "Complaint saved, but the email was not sent.",
                        level=messages.ERROR
                    )

            except Exception as e:
                self.message_user(
                    request,
                    f"Complaint saved, but email failed: {e}",
                    level=messages.ERROR
                )


@admin.register(ComplaintFeedback)
class ComplaintFeedbackAdmin(admin.ModelAdmin):

    list_display = (
        'complaint',
        'student',
        'rating',
        'comment',
        'created_at'
    )

    list_filter = ('rating', 'created_at')

    search_fields = (
        'complaint__title',
        'student__username',
        'comment'
    )

    readonly_fields = ('created_at',)

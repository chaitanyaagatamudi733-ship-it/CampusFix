
from django.contrib import admin, messages
from django.utils.html import format_html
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
        super().save_model(request, obj, form, change)

        self.message_user(
            request,
            "Complaint updated successfully.",
            level=messages.SUCCESS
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

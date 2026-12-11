from django.contrib import admin
from .models import StudentProfile


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):

    list_display = ('user', 'regd_no')

    search_fields = ('user__username', 'regd_no')

# Register your models here.


from django.db import models
from django.contrib.auth.models import User


class StudentProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    regd_no = models.CharField(
        max_length=20,
        unique=True
    )

    def __str__(self):
        return self.regd_no

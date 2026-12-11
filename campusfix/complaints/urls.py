
from django.urls import path
from . import views

urlpatterns = [
    path(
        'feedback/<int:complaint_id>/',
        views.submit_feedback,
        name='submit_feedback'
    ),
]

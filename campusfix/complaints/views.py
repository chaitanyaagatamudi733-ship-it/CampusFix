
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Complaint, ComplaintFeedback


@login_required
def submit_feedback(request, complaint_id):

    complaint = get_object_or_404(
        Complaint,
        id=complaint_id,
        student=request.user
    )

    if complaint.status != 'Resolved':
        messages.error(
            request,
            "Feedback can only be submitted for resolved complaints."
        )
        return redirect('complaint_status')

    if ComplaintFeedback.objects.filter(
        complaint=complaint
    ).exists():
        messages.warning(
            request,
            "You have already submitted feedback for this complaint."
        )
        return redirect('complaint_status')

    if request.method == 'POST':

        rating = request.POST.get('rating')
        comment = request.POST.get('comment', '').strip()

        if rating not in ['1', '2', '3', '4', '5']:
            messages.error(request, "Please select a valid rating.")
            return redirect(
                'submit_feedback',
                complaint_id=complaint.id
            )

        ComplaintFeedback.objects.create(
            complaint=complaint,
            student=request.user,
            rating=int(rating),
            comment=comment
        )

        messages.success(
            request,
            "Thank you! Your feedback has been submitted successfully."
        )

        return redirect('complaint_status')

    return render(
        request,
        'complaints/submit_feedback.html',
        {'complaint': complaint}
    )


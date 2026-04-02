from django.views.generic import ListView, CreateView
from django.urls import reverse_lazy
from django.contrib.messages.views import SuccessMessageMixin
from .models import Issue
from .forms import IssueForm

class NoticeboardView(ListView):
    model = Issue
    template_name = 'noticeboard.html'
    context_object_name = 'issues'
    ordering = ['-id']

class ReportIssueView(SuccessMessageMixin, CreateView):
    model = Issue
    form_class = IssueForm
    template_name = 'report_issue.html'
    success_url = reverse_lazy('noticeboard')
    success_message = "Your issue has been reported successfully!"

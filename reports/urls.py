from django.urls import path
from .views import NoticeboardView, ReportIssueView

urlpatterns = [
    path('', NoticeboardView.as_view(), name='noticeboard'),
    path('report/', ReportIssueView.as_view(), name='report_issue'),
]

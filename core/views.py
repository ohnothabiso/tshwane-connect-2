from django.views.generic import ListView
from reports.models import Issue

class HomeView(ListView):
    model = Issue
    template_name = 'home.html'
    context_object_name = 'issues'
    ordering = ['-id']

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        qs = Issue.objects.all()
        context['total_issues'] = qs.count()
        context['water_issues'] = qs.filter(category='Water').count()
        context['electricity_issues'] = qs.filter(category='Electricity').count()
        context['road_issues'] = qs.filter(category='Road').count()
        context['waste_issues'] = qs.filter(category='Waste').count()
        return context

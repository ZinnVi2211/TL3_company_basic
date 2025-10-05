from django.shortcuts import render, get_object_or_404

from company_app.models import Portfolio, Team


# Create your views here.
def index(request):
    return render(request, 'index.html')


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')


def services(request):
    return render(request, 'services.html')


def service_details(request):
    return render(request, 'service-details.html')


def blog(request):
    return render(request, 'blog.html')


def blog_details(request):
    return render(request, 'blog-details.html')


def portfolio(request):
    accPort = Portfolio.objects.all()
    dict = {
        'accPort': accPort,
        'title': Portfolio,
    }
    return render(request, 'portfolio.html', context=dict)


def portfolio_details(request, pk):
    port = Portfolio.objects.all()
    project = get_object_or_404(Portfolio, pk=pk)
    dict = {
        'project': project,
        'port': port,
        'title': Portfolio,
    }
    return render(request, 'portfolio_details.html', context=dict)


def start_page(request):
    return render(request, 'start_page.html')


def team(request):
    accTeam = Team.objects.all()
    dict = {
        'accTeam': accTeam,
        'title': Team,
    }
    return render(request, 'team.html', context=dict)


def testimonials(request):
    return render(request, 'testimonials.html')


def pricing(request):
    return render(request, 'pricing.html')

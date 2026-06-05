from django.shortcuts import render
from django.views.generic import TemplateView


class HomeView(TemplateView):

    template_name = "pages/home.html"


class InfoView(TemplateView):

    template_name = "pages/info.html"


def about_view(request):
    return render(request, "pages/about.html")

from django.urls import path

from . import views

urlpatterns = [
    path("", views.HomeView.as_view(), name="home"),
    path("info/", views.InfoView.as_view(), name="info"),
    path("about/", views.about_view, name="about"),
]

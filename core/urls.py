from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("services/", views.services, name="services"),
    path("products/", views.products, name="products"),
    path("contact/", views.contact, name="contact"),
    path("calculator/", views.calculator, name="calculator"),

    path("track-project/", views.track_project, name="track_project"),
    path(
        "approve-quotation/<str:reference>/",
        views.approve_quotation,
        name="approve_quotation"
    ),
]
from django.urls import path
from . import views

app_name = "events"

urlpatterns = [
    path("", views.index, name="index"),
    path("signup/", views.signup, name="signup"),
    path("login/", views.handelogin, name="login"),
    path("logout/", views.handelogout, name="logout"),
    path("booking/", views.booking, name="booking"),
    path("contact/", views.contact, name="contact"),
]

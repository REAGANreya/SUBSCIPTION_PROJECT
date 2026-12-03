from django.contrib import admin
from django.urls import path
from predictor import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.dashboard, name="dashboard"),
    path("predict/", views.predict, name="predict"),
    path("history/", views.history, name="history"),
    path("analytics/", views.analytics, name="analytics"),
    path("about/", views.about, name="about"),
]

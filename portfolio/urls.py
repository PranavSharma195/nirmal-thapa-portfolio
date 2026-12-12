from django.conf import settings
from django.contrib import admin
from django.urls import include, path

urlpatterns = [path("", include("main.urls"))]

if settings.DATABASE_URL or not settings.ON_VERCEL:  # the admin needs a database
    urlpatterns.insert(0, path(settings.ADMIN_PATH, admin.site.urls))

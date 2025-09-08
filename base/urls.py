from django.urls import re_path, include
from base.views import view_dashboard, home

urlpatterns = [
    re_path(r'^$', home),
    re_path(r'^dashboard/$', view_dashboard)
]
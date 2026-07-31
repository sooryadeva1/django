from django.urls import path

from .views import TerminalView, CommandView

app_name = 'asthra'

urlpatterns = [
    path('', TerminalView.as_view(), name='terminal'),
    path('api/command/', CommandView.as_view(), name='command'),
]

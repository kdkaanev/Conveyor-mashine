
from django.urls import path
from . views import conveyor_history, conveyor_status, alarm_history, production_rate, production_statistics

app_name = 'api'
urlpatterns = [
    path('status/', conveyor_status, name='conveyor_status'),
    path('history/', conveyor_history, name='conveyor-history'),
    path('alarms/', alarm_history, name='alarm-history'),
    path('production-rate/', production_rate, name='production-rate'),
    path('statistics/', production_statistics, name='production-statistics'),
]   
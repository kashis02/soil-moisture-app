from django.contrib import admin
from django.urls import path
from soil.views import add_soil_data, history

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', add_soil_data),
    path('add/', add_soil_data, name='add_soil'),
    path('history/', history, name='history'),
]

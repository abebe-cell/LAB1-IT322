from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('hub/', include('integration_hub.urls')),  # points to the file you just wrote
]
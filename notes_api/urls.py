from django.contrib import admin
from django.urls import path, include   # ✅ include MUST be imported here


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('notes.urls')),

]

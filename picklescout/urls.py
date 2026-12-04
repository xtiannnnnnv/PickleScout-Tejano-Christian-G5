"""
URL configuration for PickleScout project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from courts.views import landing_page

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('courts/', include('courts.urls')),
    path('dashboard/', include('dashboard.urls')),
    path('', landing_page, name='landing'),
]

# Serve media files during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

handler404 = 'picklescout.views.custom_404'

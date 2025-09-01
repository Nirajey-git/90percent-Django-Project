"""
URL configuration for ninetypercent project.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),
    
    # Website app - all URLs are now in the website app
    path('', include('website.urls', namespace='website')),
    
    # Favicon redirect
    path('favicon.ico', RedirectView.as_view(url='/static/images/favicon.ico')),
]

# Serve static files in development
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# Custom error handlers
handler400 = 'website.error_handlers.bad_request'
handler403 = 'website.error_handlers.permission_denied'
handler404 = 'website.error_handlers.page_not_found'
handler500 = 'website.error_handlers.server_error'

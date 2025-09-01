from django.urls import path
from . import views

app_name = 'website'

urlpatterns = [
    # Home
    path('', views.HomeView.as_view(), name='home'),
    
    # About
    path('about/', views.AboutView.as_view(), name='about'),
    
    # Services
    path('services/', views.ServiceListView.as_view(), name='services'),
    path('services/<slug:slug>/', views.ServiceDetailView.as_view(), name='service_detail'),
    
    # Blog
    path('blog/', views.BlogPostListView.as_view(), name='blog_list'),
    path('blog/<slug:slug>/', views.BlogPostDetailView.as_view(), name='blog_detail'),
    
    # Values
    path('values/', views.ValuesView.as_view(), name='values'),
    
    # Contact
    path('contact/', views.ContactView.as_view(), name='contact'),
]

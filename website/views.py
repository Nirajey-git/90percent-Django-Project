from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView, FormView
from django.urls import reverse_lazy, reverse
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.utils import timezone
from django.db import models
from django.db.models import Q, Count
from .models import (
    HomeContent, AboutContent, Service, BlogPost, 
    Value, TeamMember, ContactSubmission, SiteSetting, Category
)
from .forms import ContactForm


def get_site_settings():
    """Utility function to get or create site settings"""
    return SiteSetting.objects.first() or SiteSetting.objects.create()


class HomeView(TemplateView):
    template_name = 'website/home.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['site_settings'] = get_site_settings()
        
        # Get or create home content
        home_content = HomeContent.objects.first()
        if not home_content:
            home_content = HomeContent.objects.create(
                title="Welcome to Green Energy",
                subtitle="Sustainable solutions for a better tomorrow",
                about_title="About Us",
                about_content="We are committed to providing sustainable energy solutions.",
                service_title="Our Services",
                service_subtitle="Discover our comprehensive range of services",
                values_title="Our Values",
                values_subtitle="Guiding principles that drive our mission",
                cta_title="Ready to make a change?",
                cta_content="Contact us today to learn more about our services.",
                cta_button_text="Get Started"
            )
        context['home'] = home_content
        
        # Get featured services
        context['services'] = Service.objects.filter(is_featured=True)[:6]
        
        # Get values (show default values if none exist)
        values = list(Value.objects.all()[:4])
        if not values:
            values = [
                Value(
                    title='Sustainability',
                    description='We are committed to environmental responsibility and sustainable practices.',
                    icon='fas fa-leaf'
                ),
                Value(
                    title='Integrity',
                    description='We conduct our business with honesty, transparency, and ethical practices.',
                    icon='fas fa-handshake'
                ),
                Value(
                    title='Innovation',
                    description='We embrace new technologies and creative solutions to drive progress.',
                    icon='fas fa-lightbulb'
                ),
                Value(
                    title='Community',
                    description='We believe in building strong relationships with our clients and communities.',
                    icon='fas fa-users'
                )
            ]
        context['values'] = values
        
        # Get recent blog posts
        context['recent_posts'] = BlogPost.objects.filter(
            is_published=True,
            published_date__lte=timezone.now()
        ).order_by('-published_date')[:3]
        
        # Add animation context
        context['animate'] = True
        
        return context


class AboutView(TemplateView):
    template_name = 'website/about.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['site_settings'] = get_site_settings()
        
        # Get or create about content
        about_content = AboutContent.objects.first()
        if not about_content:
            about_content = AboutContent.objects.create(
                title="About Us",
                subtitle="Learn more about our mission and vision",
                content="""We are a team of dedicated professionals committed to providing sustainable energy solutions. 
                Our mission is to help businesses and individuals transition to cleaner, more efficient energy sources.""",
                mission="To provide innovative and sustainable energy solutions that make a positive impact on the environment and society.",
                vision="A world powered by clean, renewable energy sources that ensure a sustainable future for generations to come.",
                values_title="Our Core Values",
                values_subtitle="Guiding principles that define who we are",
                team_title="Our Team",
                team_subtitle="Meet the people behind our success"
            )
        context['about'] = about_content
        
        # Get team members
        context['team_members'] = TeamMember.objects.all().order_by('order')
        
        # Get values
        context['values'] = Value.objects.all()
        
        return context


class ServiceListView(ListView):
    model = Service
    template_name = 'website/services.html'
    context_object_name = 'services'
    paginate_by = 6
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['site_settings'] = get_site_settings()
        
        # Get about content for the header
        about_content = AboutContent.objects.first()
        if about_content:
            context['page_title'] = "Our Services"
            context['page_subtitle'] = about_content.team_subtitle if hasattr(about_content, 'team_subtitle') else ""
        
        return context


class ServiceDetailView(DetailView):
    model = Service
    template_name = 'website/service_detail.html'
    context_object_name = 'service'
    slug_url_kwarg = 'slug'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['site_settings'] = get_site_settings()
        
        # Get other services for recommendations
        context['other_services'] = Service.objects.exclude(
            pk=self.object.pk
        ).order_by('?')[:3]
        
        return context


class BlogPostListView(ListView):
    model = BlogPost
    template_name = 'website/blog.html'
    context_object_name = 'posts'
    paginate_by = 6
    
    def get_queryset(self):
        queryset = BlogPost.objects.filter(
            is_published=True,
            published_date__lte=timezone.now()
        ).order_by('-published_date')
        
        # Filter by category if specified
        category_slug = self.request.GET.get('category')
        if category_slug:
            queryset = queryset.filter(categories__slug=category_slug)
            
        # Filter by search query if specified
        search_query = self.request.GET.get('q')
        if search_query:
            queryset = queryset.filter(
                Q(title__icontains=search_query) |
                Q(content__icontains=search_query) |
                Q(excerpt__icontains=search_query)
            )
            
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['site_settings'] = get_site_settings()
        context['page_title'] = "Our Blog"
        context['page_subtitle'] = "Latest news and insights about sustainable energy"
        
        # Add recent posts for sidebar
        context['recent_posts'] = BlogPost.objects.filter(
            is_published=True,
            published_date__lte=timezone.now()
        ).order_by('-published_date')[:5]
        
        # Add categories with post counts for sidebar
        context['categories'] = Category.objects.annotate(
            post_count=Count('blogpost', filter=Q(blogpost__is_published=True))
        ).filter(post_count__gt=0)
        
        # Add search query to context
        context['search_query'] = self.request.GET.get('q', '')
        context['current_category'] = self.request.GET.get('category', '')
        
        return context


class BlogPostDetailView(DetailView):
    model = BlogPost
    template_name = 'website/blog_detail.html'
    context_object_name = 'post'
    slug_url_kwarg = 'slug'
    
    def get_queryset(self):
        return BlogPost.objects.filter(
            is_published=True,
            published_date__lte=timezone.now()
        )
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['site_settings'] = get_site_settings()
        
        # Get recent posts for sidebar
        context['recent_posts'] = BlogPost.objects.filter(
            is_published=True,
            published_date__lte=timezone.now()
        ).exclude(pk=self.object.pk).order_by('-published_date')[:5]
        
        return context


class ValuesView(TemplateView):
    template_name = 'website/values.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['site_settings'] = get_site_settings()
        
        # Get about content for the header
        about_content = AboutContent.objects.first()
        if about_content:
            context['page_title'] = about_content.values_title if hasattr(about_content, 'values_title') else "Our Values"
            context['page_subtitle'] = about_content.values_subtitle if hasattr(about_content, 'values_subtitle') else ""
        
        # Get all values
        context['values'] = Value.objects.all().order_by('order')
        
        return context


class ContactView(FormView):
    template_name = 'website/contact.html'
    form_class = ContactForm
    success_url = reverse_lazy('contact')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['site_settings'] = get_site_settings()
        context['page_title'] = "Contact Us"
        context['page_subtitle'] = "Get in touch with our team"
        return context
    
    def form_valid(self, form):
        # Save the contact submission
        submission = form.save(commit=False)
        submission.save()
        
        # Send notification email (you can implement this)
        # send_contact_notification(submission)
        
        messages.success(
            self.request,
            'Thank you for your message! We will get back to you soon.'
        )
        return super().form_valid(form)
    
    def form_invalid(self, form):
        messages.error(
            self.request,
            'There was an error with your submission. Please check the form and try again.'
        )
        return super().form_invalid(form)

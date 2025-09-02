from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from django.core.validators import MinLengthValidator


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class HomeContent(TimeStampedModel):
    title = models.CharField(max_length=200)
    subtitle = models.TextField()
    hero_image = models.ImageField(upload_to='home/', null=True, blank=True)
    about_title = models.CharField(max_length=200)
    about_content = models.TextField()
    about_image = models.ImageField(upload_to='about/', null=True, blank=True)
    service_title = models.CharField(max_length=200)
    service_subtitle = models.TextField()
    values_title = models.CharField(max_length=200)
    values_subtitle = models.TextField()
    cta_title = models.CharField(max_length=200)
    cta_content = models.TextField()
    cta_button_text = models.CharField(max_length=50, default='Get Started')

    def __str__(self):
        return "Home Content"

    class Meta:
        verbose_name = "Home Content"
        verbose_name_plural = "Home Content"


class AboutContent(TimeStampedModel):
    title = models.CharField(max_length=200)
    subtitle = models.TextField()
    content = models.TextField()
    image = models.ImageField(upload_to='about/', null=True, blank=True)
    mission = models.TextField()
    vision = models.TextField()
    values_title = models.CharField(max_length=200)
    values_subtitle = models.TextField()
    team_title = models.CharField(max_length=200)
    team_subtitle = models.TextField()

    def __str__(self):
        return "About Content"

    class Meta:
        verbose_name = "About Content"
        verbose_name_plural = "About Content"


class Service(TimeStampedModel):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    icon = models.CharField(max_length=100, help_text="Font Awesome icon class")
    short_description = models.TextField()
    description = models.TextField()
    image = models.ImageField(upload_to='services/', null=True, blank=True)
    is_featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('website:service_detail', kwargs={'slug': self.slug})

    class Meta:
        ordering = ['order', 'title']


class Category(TimeStampedModel):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    description = models.TextField(blank=True)
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name_plural = "Categories"


class BlogPost(TimeStampedModel):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    content = models.TextField()
    excerpt = models.TextField(max_length=300, help_text="A short summary of the blog post")
    featured_image = models.ImageField(upload_to='blog/', null=True, blank=True)
    is_published = models.BooleanField(default=False)
    published_date = models.DateTimeField(blank=True, null=True)
    author = models.CharField(max_length=100, default="Admin")
    meta_title = models.CharField(max_length=200, blank=True)
    meta_description = models.TextField(blank=True)
    categories = models.ManyToManyField(Category, related_name='blog_posts', blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        if self.is_published and not self.published_date:
            from django.utils import timezone
            self.published_date = timezone.now()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('website:blog_detail', kwargs={'slug': self.slug})

    class Meta:
        ordering = ['-published_date']


class Value(TimeStampedModel):
    title = models.CharField(max_length=200)
    description = models.TextField()
    icon = models.CharField(max_length=100, help_text="Font Awesome icon class")
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['order']


class TeamMember(TimeStampedModel):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    bio = models.TextField()
    image = models.ImageField(upload_to='team/', null=True, blank=True)
    twitter = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    email = models.EmailField(blank=True)
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.name} - {self.position}"

    class Meta:
        ordering = ['order']


class ContactSubmission(TimeStampedModel):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    subject = models.CharField(max_length=200)
    message = models.TextField(validators=[MinLengthValidator(10)])
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.name} - {self.subject}"

    class Meta:
        verbose_name = "Contact Submission"
        verbose_name_plural = "Contact Submissions"
        ordering = ['-created_at']


class SiteSetting(TimeStampedModel):
    site_name = models.CharField(max_length=100, default="Green Energy")
    site_logo = models.ImageField(upload_to='site/', blank=True)
    favicon = models.ImageField(upload_to='site/', blank=True)
    contact_email = models.EmailField(default="info@greenenergy.com")
    contact_phone = models.CharField(max_length=20, default="+1 234 567 890")
    address = models.TextField(default="123 Green Street, Eco City, EC1 1AA")
    facebook_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    about_short = models.TextField(blank=True, help_text="Short about text for footer")
    copyright_text = models.CharField(max_length=200, default="© 2023 Green Energy. All rights reserved.")

    def __str__(self):
        return "Site Settings"

    class Meta:
        verbose_name = "Site Setting"
        verbose_name_plural = "Site Settings"

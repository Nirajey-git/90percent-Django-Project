from .models import SiteSetting

def site_settings(request):
    """
    Make site settings available in all templates
    """
    return {
        'site_settings': SiteSetting.objects.first() or {}
    }

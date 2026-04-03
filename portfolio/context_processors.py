from django.conf import settings
from .models import Profile

def site_profile(request):
    """Provide site-wide metadata and profile to all templates."""
    try:
        profile = Profile.objects.first()
    except:
        profile = None
    
    site_url = getattr(settings, 'SITE_URL', f"{request.scheme}://{request.get_host()}").rstrip('/')
    site_name = 'Abid Hussain Portfolio'
    profile_name = getattr(profile, 'name', 'Abid Hussain')
    default_description = 'Python Developer, Data Scientist, and AI Specialist building Django apps, automation, and AI products.'
    meta_image = f"{site_url}{profile.profile_image.url}" if profile and profile.profile_image else f"{site_url}/static/professional_headshot.jpg"
    route_name = getattr(getattr(request, 'resolver_match', None), 'url_name', '') or ''

    page_meta = {
        'home': (f'{profile_name} | Python Developer, Data Scientist & AI Specialist', 'Python Developer, Data Scientist, and AI Specialist building Django apps, automation, and data-driven products.'),
        'about': (f'About - {profile_name}', 'Learn about Abid Hussain\'s background, technical focus, and approach to building Python, Django, and AI solutions.'),
        'skills': (f'Skills - {profile_name}', 'A focused overview of Python, Django, AI, data science, automation, and collaboration strengths.'),
        'projects': (f'Projects - {profile_name}', 'Browse selected Python, Django, AI, and automation projects built for practical outcomes.'),
        'services': (f'Services - {profile_name}', 'Explore Django development, data science, AI, and automation services tailored to business needs.'),
        'contact': (f'Contact - {profile_name}', 'Contact Abid Hussain to discuss your next Python, Django, AI, or automation project.'),
        'blogs': (f'Blogs - {profile_name}', 'Read practical notes on Python, Django, data science, AI, and product delivery.'),
    }

    page_title, page_description = page_meta.get(route_name, (f'{profile_name} | Portfolio', default_description))
    
    return {
        'site_profile': profile,
        'site_url': site_url,
        'site_name': site_name,
        'meta_title': page_title,
        'meta_description': page_description,
        'meta_image': meta_image,
        'meta_image_alt': f'{profile_name} portfolio preview',
        'meta_robots': 'noindex,nofollow' if settings.DEBUG else 'index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1',
        'meta_keywords': 'Python, Django, Data Science, AI, Machine Learning, Web Development, Automation, Portfolio',
        'meta_author': profile_name,
    }

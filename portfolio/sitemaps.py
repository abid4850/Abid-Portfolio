from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from .models import Project, Blog

class StaticViewSitemap(Sitemap):
    priority = 0.5
    changefreq = 'daily'

    def items(self):
        return ['portfolio:home', 'portfolio:about', 'portfolio:projects', 'portfolio:services', 'portfolio:skills', 'portfolio:contact', 'portfolio:blogs']

    def location(self, item):
        return reverse(item)

class ProjectSitemap(Sitemap):
    changefreq = 'weekly'
    priority = 0.7

    def items(self):
        return Project.objects.all()

    def location(self, obj):
        return reverse('portfolio:project_detail', args=[str(obj.id)])

    def lastmod(self, obj):
        return obj.created_at


class BlogSitemap(Sitemap):
    changefreq = 'weekly'
    priority = 0.7

    def items(self):
        return Blog.objects.all()

    def location(self, obj):
        return reverse('portfolio:blog_detail', args=[obj.slug])

    def lastmod(self, obj):
        return obj.published_date or obj.created_at.date()
from django import forms
from django.contrib import admin
from django.utils.html import format_html
from ckeditor.widgets import CKEditorWidget

from .models import Profile, SkillCategory, Skill, Education, Project, Service, Contact, Blog, BlogInlineImage

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'created_at']
    search_fields = ['name', 'email']

@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'description', 'created_at']
    search_fields = ['name']

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'proficiency', 'created_at']
    list_filter = ['category', 'proficiency']
    search_fields = ['name']

@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ['degree', 'institution', 'year', 'created_at']
    list_filter = ['year']
    search_fields = ['degree', 'institution']

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'featured', 'created_at']
    list_filter = ['featured', 'created_at']
    search_fields = ['title', 'technologies']

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['title', 'created_at']
    search_fields = ['title']

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'responded', 'created_at']
    list_filter = ['responded', 'created_at']
    search_fields = ['name', 'email', 'subject']
    readonly_fields = ['created_at']


class BlogInlineImageInline(admin.StackedInline):
    model = BlogInlineImage
    extra = 1
    fields = ['key', 'image', 'alt_text', 'caption']


class BlogAdminForm(forms.ModelForm):
    content = forms.CharField(widget=CKEditorWidget(config_name='blog_editor'))

    class Meta:
        model = Blog
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['content'].help_text = (
            'Insert inline images anywhere with tokens like [[img:intro]] and add matching keys below in "Inline Content Images".'
        )


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    form = BlogAdminForm
    inlines = [BlogInlineImageInline]
    list_display = ['title', 'slug', 'published_date', 'has_secondary_image', 'created_at']
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ['title', 'excerpt', 'content']
    readonly_fields = ['inline_image_guide']
    fieldsets = (
        ('Content', {
            'fields': ('title', 'slug', 'excerpt', 'content', 'published_date')
        }),
        ('Images', {
            'fields': ('image', 'secondary_image')
        }),
        ('Inline Content Guide', {
            'fields': ('inline_image_guide',)
        }),
    )

    @admin.display(boolean=True, description='2nd image')
    def has_secondary_image(self, obj):
        return bool(obj.secondary_image)

    @admin.display(description='How to insert inline images')
    def inline_image_guide(self, obj):
        return format_html(
            '<div style="max-width:720px;">'
            '<p><strong>Place images anywhere:</strong> write tokens in content like <code>[[img:intro]]</code>.</p>'
            '<p>Then add an Inline Content Image row with key <code>intro</code>.</p>'
            '<p><strong>Example:</strong> <code>&lt;p&gt;Opening paragraph...&lt;/p&gt; [[img:architecture]] &lt;p&gt;Next section...&lt;/p&gt;</code></p>'
            '</div>'
        )

    class Media:
        js = ('admin/js/blog_inline_token_helper.js',)

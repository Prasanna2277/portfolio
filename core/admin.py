from django.contrib import admin
from django.utils.html import format_html
from .models import Profile, Skill, Experience, Project, Certification, Achievement, ContactMessage


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Personal Info', {
            'fields': ('name', 'title', 'tagline', 'profile_image', 'email', 'phone', 'location')
        }),
        ('About', {
            'fields': ('about_short', 'about_long')
        }),
        ('Education', {
            'fields': ('degree', 'university', 'cgpa', 'grad_year')
        }),
        ('Links', {
            'fields': ('github_url', 'linkedin_url', 'resume_url')
        }),
        ('SEO', {
            'fields': ('meta_description',),
            'classes': ('collapse',)
        }),
    )


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'proficiency', 'is_featured', 'order')
    list_editable = ('proficiency', 'is_featured', 'order')
    list_filter = ('category', 'is_featured')
    search_fields = ('name',)
    ordering = ('category', 'order')


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('role', 'company', 'duration', 'is_current', 'order')
    list_editable = ('order', 'is_current')
    ordering = ('order',)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'is_featured', 'is_published', 'order', 'github_link')
    list_editable = ('is_featured', 'is_published', 'order', 'category')
    list_filter = ('category', 'is_featured', 'is_published')
    search_fields = ('title', 'description', 'tech_stack')
    fieldsets = (
        ('Basic Info', {
            'fields': ('title', 'subtitle', 'category', 'image', 'is_featured', 'is_published', 'order')
        }),
        ('Content', {
            'fields': ('description', 'tech_stack', 'publication')
        }),
        ('Links', {
            'fields': ('github_url', 'live_url')
        }),
    )

    def github_link(self, obj):
        if obj.github_url:
            return format_html('<a href="{}" target="_blank">GitHub →</a>', obj.github_url)
        return '—'
    github_link.short_description = 'GitHub'


@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ('name', 'issuer', 'date', 'order')
    list_editable = ('order',)


@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ('title', 'date', 'order')
    list_editable = ('order',)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at', 'is_read')
    list_editable = ('is_read',)
    list_filter = ('is_read', 'created_at')
    readonly_fields = ('name', 'email', 'subject', 'message', 'created_at')
    ordering = ('-created_at',)

    def has_add_permission(self, request):
        return False

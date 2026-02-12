from django.contrib import admin

from invites.models import Category, Tag, City, Invite


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'description')
    search_fields = ('name',)
    ordering = ('id',)


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slug', 'color')
    search_fields = ('name', 'slug')
    ordering = ('id',)


@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)
    ordering = ('id',)


@admin.register(Invite)
class InviteAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'category', 'city', 'date_event', 'capacity', 'place', 'created_at')
    search_fields = ('title', 'description', 'place')
    list_filter = ('category', 'city', 'date_event')
    ordering = ('id',)
    filter_horizontal = ('tags',)

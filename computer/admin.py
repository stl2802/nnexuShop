from django.contrib import admin
from .models import PC, Notebook, WorkStation,Server

# Register your models here.
@admin.register(PC)
class PCAdmin(admin.ModelAdmin):
    list_display = [
        'name',
        'price',
        'motherboard',
        'processor',
        'video_card'
    ]
    list_display_links=['name']
    list_filter = [
        'price',
        'motherboard',
        'processor',
        'video_card',
        'ram',
        'storage',
        'cooler',
        'power_supply'   
    ]

    search_fields=[
        'name',
        'motherboard',
        'processor',
        'video_card'
    ]

    add_fieldsets = (
        (
            'Основная информация',
            {'fields': ('name', 'description','price','is_available')},
        ),
        ('компоненты', {
            'fields': (''
                'motherboard',
                'processor',
                'video_card',
                'ram',
                'storage',
                'cooler',
                'power_supply',
                'case' 
                    )
        }),
    )

    edit_fieldsets = (
        (
            'Основная информация',
            {'fields': ('name', 'description','price','is_available')},
        ),
        ('компоненты', {
            'fields': (''
                'motherboard',
                'processor',
                'video_card',
                'ram',
                'storage',
                'cooler',
                'power_supply',
                'case' 
                    )
        }),
    )

    ordering = ('email',)
    list_per_page = 25
    preserve_filters = True
    show_full_result_count = True
    save_on_top = True

@admin.register(Notebook)
class NotebookAdmin(admin.ModelAdmin):
    list_display = [
        'name',
        'price',
        'motherboard',
        'processor',
        'video_card',
        'weight',
        'battery_capacity'
    ]
    list_display_links=['name']
    list_filter = [
        'weight',
        'price',
        'motherboard',
        'processor',
        'video_card',
        'ram',
        'storage',
    ]

    search_fields=[
        'name',
        'motherboard',
        'processor',
        'video_card'
    ]

    add_fieldsets = (
        (
            'Основная информация',
            {'fields': ('name', 'description','price','is_available')},
        ),
        ('компоненты', {
            'fields': (''
                'motherboard',
                'processor',
                'video_card',
                'ram',
                'storage',
                'weight',
                'battery_capacity',
                'screen_resolution',
                'screen_size'
                )
        }),
    )

    edit_fieldsets = (
        (
            'Основная информация',
            {'fields': ('name', 'description','price','is_available')},
        ),
        ('компоненты', {
            'fields': (''
                'motherboard',
                'processor',
                'video_card',
                'ram',
                'storage',
                'screen_size',
                'screen_resolution',
                'battery_capacity',
                'weight'
                    )
        }),
    )

    ordering = ('email',)
    list_per_page = 25
    preserve_filters = True
    show_full_result_count = True
    save_on_top = True

@admin.register(WorkStation)
class WorkStationAdmin(admin.ModelAdmin):

@admin.register(Server)
class ServerAdmin(admin.ModelAdmin):
    list_display = [
        'name',
        'price',
        'motherboard',
        'processor',
        'video_card'
    ]
    list_display_links=['name']
    list_filter = [
        'price',
        'motherboard',
        'processor',
        'video_card',
        'ram',
        'storage',
        'cooler',
        'power_supply'
    ]

    search_fields=[
        'name',
        'motherboard',
        'processor',
        'video_card'
    ]

    add_fieldsets = (
        (
            'Основная информация',
            {'fields': ('name', 'description', 'price', 'is_available')},
        ),
        ('компоненты', {
            'fields': (''
                'motherboard',
                'processor',
                'video_card',
                'ram',
                'storage',
                'cooler',
                'power_supply',
                'case'
                    )
        }),
    )

    edit_fieldsets = (
        (
            'Основная информация',
            {'fields': ('name', 'description', 'price', 'is_available')},
        ),
        ('компоненты', {
            'fields': (''
                'motherboard',
                'processor',
                'video_card',
                'ram',
                'storage',
                'cooler',
                'power_supply',
                'case'
                    )
        }),
    )

    ordering = ('email',)
    list_per_page = 25
    preserve_filters = True
    show_full_result_count = True
    save_on_top = True

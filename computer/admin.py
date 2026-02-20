from django.contrib import admin
from .models import PC, Notebook, WorkStation, Server


@admin.register(PC)
class PCAdmin(admin.ModelAdmin):
    list_display = ['name', 'get_price_display', 'status', 'is_available', 'processor', 'video_card', 'created_at']
    list_display_links = ['name']
    list_filter = ['is_available', 'status', 'created_at', 'processor__manufacturer', 'video_card__manufacturer']
    search_fields = ['name', 'description', 'processor__title', 'video_card__title', 'motherboard__title']
    readonly_fields = ['price', 'created_at', 'updated_at']
    date_hierarchy = 'created_at'
    raw_id_fields = ['motherboard', 'processor', 'video_card', 'ram', 'storage', 'cooler', 'power_supply', 'case']
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'description', 'status', 'is_available', 'price')
        }),
        ('Компоненты', {
            'fields': ('motherboard', 'processor', 'video_card', 'ram', 'storage', 'cooler', 'power_supply', 'case')
        }),
        ('Даты', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    @admin.display(description='Цена', ordering='price')
    def get_price_display(self, obj):
        return f'{obj.price:,.2f} ₽'
    
    ordering = ['-created_at']
    list_per_page = 25
    save_on_top = True


@admin.register(Notebook)
class NotebookAdmin(admin.ModelAdmin):
    list_display = ['name', 'get_price_display', 'status', 'processor', 'screen_size', 'weight', 'created_at']
    list_display_links = ['name']
    list_filter = ['is_available', 'status', 'created_at', 'screen_size', 'processor__manufacturer']
    search_fields = ['name', 'description', 'processor__title']
    readonly_fields = ['price', 'created_at', 'updated_at']
    date_hierarchy = 'created_at'
    raw_id_fields = ['processor', 'video_card', 'ram', 'storage']
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'description', 'status', 'is_available', 'price')
        }),
        ('Компоненты', {
            'fields': ('processor', 'video_card', 'ram', 'storage')
        }),
        ('Характеристики ноутбука', {
            'fields': ('screen_size', 'screen_resolution', 'battery_capacity', 'weight')
        }),
        ('Даты', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    @admin.display(description='Цена', ordering='price')
    def get_price_display(self, obj):
        return f'{obj.price:,.2f} ₽'
    
    ordering = ['-created_at']
    list_per_page = 25
    save_on_top = True


@admin.register(WorkStation)
class WorkStationAdmin(admin.ModelAdmin):
    list_display = ['name', 'get_price_display', 'status', 'processor', 'video_card', 'ecc_memory', 'created_at']
    list_display_links = ['name']
    list_filter = ['is_available', 'status', 'ecc_memory', 'raid_support', 'created_at']
    search_fields = ['name', 'description', 'processor__title', 'video_card__title']
    readonly_fields = ['price', 'created_at', 'updated_at']
    date_hierarchy = 'created_at'
    raw_id_fields = ['motherboard', 'processor', 'video_card', 'ram', 'storage', 'cooler', 'power_supply', 'case']
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'description', 'status', 'is_available', 'price')
        }),
        ('Компоненты', {
            'fields': ('motherboard', 'processor', 'video_card', 'ram', 'storage', 'cooler', 'power_supply', 'case')
        }),
        ('Профессиональные функции', {
            'fields': ('ecc_memory', 'raid_support')
        }),
        ('Даты', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    @admin.display(description='Цена', ordering='price')
    def get_price_display(self, obj):
        return f'{obj.price:,.2f} ₽'
    
    ordering = ['-created_at']
    list_per_page = 25
    save_on_top = True


@admin.register(Server)
class ServerAdmin(admin.ModelAdmin):
    list_display = ['name', 'get_price_display', 'status', 'processor', 'rack_units', 'redundant_psu', 'created_at']
    list_display_links = ['name']
    list_filter = ['is_available', 'status', 'rack_units', 'redundant_psu', 'hot_swap_support', 'created_at']
    search_fields = ['name', 'description', 'processor__title']
    readonly_fields = ['price', 'created_at', 'updated_at']
    date_hierarchy = 'created_at'
    raw_id_fields = ['motherboard', 'processor', 'ram', 'storage', 'video_card', 'power_supply', 'case']
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'description', 'status', 'is_available', 'price')
        }),
        ('Компоненты', {
            'fields': ('motherboard', 'processor', 'ram', 'storage', 'video_card', 'power_supply', 'case')
        }),
        ('Серверные функции', {
            'fields': ('rack_units', 'redundant_psu', 'hot_swap_support')
        }),
        ('Даты', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    @admin.display(description='Цена', ordering='price')
    def get_price_display(self, obj):
        return f'{obj.price:,.2f} ₽'
    
    ordering = ['-created_at']
    list_per_page = 25
    save_on_top = True

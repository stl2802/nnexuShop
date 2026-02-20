from django.contrib import admin
from .models import Motherboard, Processor, VideoCard, RAM, Storage, Cooler, PowerSupply, Case


@admin.register(Motherboard)
class MotherboardAdmin(admin.ModelAdmin):
    list_display = ['title', 'price', 'manufacturer', 'socket', 'chipset', 'count_on_hand', 'possibility_order']
    list_filter = ['socket', 'chipset', 'form_factor', 'ram_type', 'possibility_order']
    search_fields = ['title', 'manufacturer', 'socket', 'chipset']
    
    fieldsets = (
        ('Общая информация', {
            'fields': ('title', 'price', 'manufacturer', 'count_on_hand', 'possibility_order')
        }),
        ('Характеристики', {
            'fields': ('socket', 'chipset', 'form_factor', 'ram_type', 'ram_slots', 'max_ram', 'm2_slots', 'pcie_slots')
        }),
    )


@admin.register(Processor)
class ProcessorAdmin(admin.ModelAdmin):
    list_display = ['title', 'price', 'manufacturer', 'socket', 'cores', 'count_on_hand', 'possibility_order']
    list_filter = ['manufacturer', 'socket', 'cores', 'integrated_graphics', 'possibility_order']
    search_fields = ['title', 'manufacturer', 'socket']
    
    fieldsets = (
        ('Общая информация', {
            'fields': ('title', 'price', 'manufacturer', 'count_on_hand', 'possibility_order')
        }),
        ('Характеристики', {
            'fields': ('socket', 'cores', 'threads', 'base_frequency', 'turbo_frequency', 'tdp', 'integrated_graphics')
        }),
    )


@admin.register(VideoCard)
class VideoCardAdmin(admin.ModelAdmin):
    list_display = ['title', 'price', 'manufacturer', 'gpu_model', 'vram', 'count_on_hand', 'possibility_order']
    list_filter = ['manufacturer', 'vram', 'vram_type', 'possibility_order']
    search_fields = ['title', 'manufacturer', 'gpu_model']
    
    fieldsets = (
        ('Общая информация', {
            'fields': ('title', 'price', 'manufacturer', 'count_on_hand', 'possibility_order')
        }),
        ('Характеристики', {
            'fields': ('gpu_model', 'vram', 'vram_type', 'power_consumption', 'recommended_psu', 'length', 'slots')
        }),
    )


@admin.register(RAM)
class RAMAdmin(admin.ModelAdmin):
    list_display = ['title', 'price', 'manufacturer', 'ram_type', 'capacity', 'frequency', 'count_on_hand', 'possibility_order']
    list_filter = ['ram_type', 'capacity', 'frequency', 'modules', 'possibility_order']
    search_fields = ['title', 'manufacturer']
    
    fieldsets = (
        ('Общая информация', {
            'fields': ('title', 'price', 'manufacturer', 'count_on_hand', 'possibility_order')
        }),
        ('Характеристики', {
            'fields': ('ram_type', 'capacity', 'frequency', 'modules', 'cas_latency')
        }),
    )


@admin.register(Storage)
class StorageAdmin(admin.ModelAdmin):
    list_display = ['title', 'price', 'manufacturer', 'storage_type', 'capacity', 'count_on_hand', 'possibility_order']
    list_filter = ['storage_type', 'capacity', 'possibility_order']
    search_fields = ['title', 'manufacturer']
    
    fieldsets = (
        ('Общая информация', {
            'fields': ('title', 'price', 'manufacturer', 'count_on_hand', 'possibility_order')
        }),
        ('Характеристики', {
            'fields': ('storage_type', 'capacity', 'read_speed', 'write_speed')
        }),
    )


@admin.register(Cooler)
class CoolerAdmin(admin.ModelAdmin):
    list_display = ['title', 'price', 'manufacturer', 'cooler_type', 'tdp_rating', 'count_on_hand', 'possibility_order']
    list_filter = ['cooler_type', 'manufacturer', 'possibility_order']
    search_fields = ['title', 'manufacturer', 'compatible_sockets']
    
    fieldsets = (
        ('Общая информация', {
            'fields': ('title', 'price', 'manufacturer', 'count_on_hand', 'possibility_order')
        }),
        ('Характеристики', {
            'fields': ('cooler_type', 'compatible_sockets', 'tdp_rating', 'height', 'radiator_size')
        }),
    )


@admin.register(PowerSupply)
class PowerSupplyAdmin(admin.ModelAdmin):
    list_display = ['title', 'price', 'manufacturer', 'wattage', 'efficiency', 'count_on_hand', 'possibility_order']
    list_filter = ['wattage', 'efficiency', 'modular', 'possibility_order']
    search_fields = ['title', 'manufacturer']
    
    fieldsets = (
        ('Общая информация', {
            'fields': ('title', 'price', 'manufacturer', 'count_on_hand', 'possibility_order')
        }),
        ('Характеристики', {
            'fields': ('wattage', 'efficiency', 'modular', 'form_factor')
        }),
    )


@admin.register(Case)
class CaseAdmin(admin.ModelAdmin):
    list_display = ['title', 'price', 'manufacturer', 'form_factor', 'max_gpu_length', 'count_on_hand', 'possibility_order']
    list_filter = ['form_factor', 'psu_included', 'manufacturer', 'possibility_order']
    search_fields = ['title', 'manufacturer']
    
    fieldsets = (
        ('Общая информация', {
            'fields': ('title', 'price', 'manufacturer', 'count_on_hand', 'possibility_order')
        }),
        ('Характеристики', {
            'fields': ('form_factor', 'max_gpu_length', 'max_cooler_height', 'psu_included')
        }),
    )


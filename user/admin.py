from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Favorite, Basket, BasketItem


class BasketItemInline(admin.TabularInline):
    model = BasketItem
    extra = 0
    readonly_fields = ['added_at']
    fields = ['content_type', 'object_id', 'item', 'quantity', 'added_at']


class BasketInline(admin.StackedInline):
    model = Basket
    extra = 0
    readonly_fields = ['created_at', 'updated_at']
    show_change_link = True


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['email', 'get_full_name', 'role', 'is_active', 'phone', 'date_joined']
    list_display_links = ['email', 'get_full_name']
    list_filter = ['role', 'is_active', 'is_staff', 'date_joined']
    search_fields = ['email', 'first_name', 'last_name', 'phone']
    ordering = ['-date_joined']
    
    fieldsets = (
        ('для входа', {'fields': ('email', 'password')}),
        ('Личная информация', {'fields': ('first_name', 'last_name', 'birth_date', 'phone', 'avatar')}),
        ('Роль и права', {'fields': ('role', 'is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Даты', {'fields': ('last_login', 'date_joined')}),
    )
    
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'password1', 'password2', 'first_name', 'last_name', 'role'),
        }),
    )
    
    readonly_fields = ['last_login', 'date_joined']
    filter_horizontal = ['groups', 'user_permissions']
    inlines = [BasketInline]
    list_per_page = 25
    save_on_top = True


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ['user', 'item', 'added_at']
    list_filter = ['added_at', 'content_type']
    search_fields = ['user__email', 'user__first_name', 'user__last_name']
    readonly_fields = ['added_at']
    autocomplete_fields = ['user']


@admin.register(Basket)
class BasketAdmin(admin.ModelAdmin):
    list_display = ['user', 'get_items_count', 'get_total_price', 'updated_at']
    list_filter = ['created_at', 'updated_at']
    search_fields = ['user__email', 'user__first_name', 'user__last_name']
    readonly_fields = ['created_at', 'updated_at', 'get_total_price']
    inlines = [BasketItemInline]
    
    def get_items_count(self, obj):
        return obj.items.count()
    get_items_count.short_description = 'Кол-во товаров'


@admin.register(BasketItem)
class BasketItemAdmin(admin.ModelAdmin):
    list_display = ['basket', 'item', 'quantity', 'get_total_price', 'added_at']
    list_filter = ['added_at', 'content_type']
    search_fields = ['basket__user__email']
    readonly_fields = ['added_at', 'get_total_price']
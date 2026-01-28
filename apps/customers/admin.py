from django.contrib import admin
from .models import Customer


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['get_full_name', 'phone', 'email', 'city', 'get_order_count', 'created_at']
    list_filter = ['city', 'email_notifications', 'created_at']
    search_fields = ['first_name_en', 'last_name_en', 'first_name_he', 'last_name_he', 
                     'phone', 'email', 'address']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('English Name', {
            'fields': ('first_name_en', 'last_name_en')
        }),
        ('Hebrew Name', {
            'fields': ('first_name_he', 'last_name_he')
        }),
        ('Contact Information', {
            'fields': ('email', 'phone', 'phone_secondary')
        }),
        ('Address', {
            'fields': ('address', 'city', 'postal_code')
        }),
        ('Preferences', {
            'fields': ('email_notifications', 'notes')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_full_name(self, obj):
        return str(obj)
    get_full_name.short_description = 'Name'
    
    def get_order_count(self, obj):
        return obj.get_order_count()
    get_order_count.short_description = 'Orders'

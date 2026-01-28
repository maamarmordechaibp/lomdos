"""
Customers models - Customer management with multilingual support
"""
from django.db import models
from django.contrib.postgres.indexes import GinIndex, BTreeIndex
from django.db.models import Q
from apps.core.models import TimeStampedModel


class Customer(TimeStampedModel):
    """
    Customer model with support for Hebrew and English names.
    Searchable by name, phone, address.
    """
    
    # Names in both languages
    first_name_en = models.CharField('First Name (English)', max_length=100, blank=True)
    last_name_en = models.CharField('Last Name (English)', max_length=100, blank=True)
    first_name_he = models.CharField('First Name (Hebrew)', max_length=100, blank=True)
    last_name_he = models.CharField('Last Name (Hebrew)', max_length=100, blank=True)
    
    # Contact information
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, db_index=True)
    phone_secondary = models.CharField('Secondary Phone', max_length=20, blank=True)
    
    # Address
    address = models.TextField(blank=True)
    city = models.CharField(max_length=100, blank=True)
    postal_code = models.CharField(max_length=20, blank=True)
    
    # Additional info
    notes = models.TextField(blank=True)
    
    # Marketing preferences
    email_notifications = models.BooleanField(default=True)
    
    class Meta:
        verbose_name = 'Customer'
        verbose_name_plural = 'Customers'
        ordering = ['last_name_en', 'first_name_en']
        indexes = [
            models.Index(fields=['phone']),
            models.Index(fields=['last_name_en', 'first_name_en']),
            models.Index(fields=['last_name_he', 'first_name_he']),
        ]
    
    def __str__(self):
        # Prefer English name, fall back to Hebrew
        if self.first_name_en or self.last_name_en:
            return f"{self.first_name_en} {self.last_name_en}".strip()
        elif self.first_name_he or self.last_name_he:
            return f"{self.first_name_he} {self.last_name_he}".strip()
        else:
            return f"Customer #{self.id}"
    
    def get_full_name_en(self):
        """Get full name in English."""
        return f"{self.first_name_en} {self.last_name_en}".strip()
    
    def get_full_name_he(self):
        """Get full name in Hebrew."""
        return f"{self.first_name_he} {self.last_name_he}".strip()
    
    def get_lifetime_value(self):
        """Calculate total purchase value for this customer."""
        from django.db.models import Sum
        total = self.orders.aggregate(total=Sum('total'))['total']
        return total or 0
    
    def get_order_count(self):
        """Get total number of orders for this customer."""
        return self.orders.count()
    
    @classmethod
    def search(cls, query):
        """
        Search customers by name (both languages), phone, or address.
        """
        if not query:
            return cls.objects.all()
        
        return cls.objects.filter(
            Q(first_name_en__icontains=query) |
            Q(last_name_en__icontains=query) |
            Q(first_name_he__icontains=query) |
            Q(last_name_he__icontains=query) |
            Q(phone__icontains=query) |
            Q(phone_secondary__icontains=query) |
            Q(address__icontains=query) |
            Q(email__icontains=query)
        ).distinct()

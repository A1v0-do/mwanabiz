from django.contrib import admin

from .models import Business, Outlet, Transaction


@admin.register(Business)
class BusinessAdmin(admin.ModelAdmin):
    list_display = ('name', 'owner', 'created_at')
    search_fields = ('name',)


@admin.register(Outlet)
class OutletAdmin(admin.ModelAdmin):
    list_display = ('name', 'business', 'location', 'is_active')
    list_filter = ('business', 'is_active')


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('date', 'outlet', 'type', 'category', 'amount', 'created_by')
    list_filter = ('type', 'outlet', 'date')
    search_fields = ('category', 'description')
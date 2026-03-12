"""Admin configuration for the tracker app."""
from django.contrib import admin

from .models import Transaction


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    """Display transactions clearly in the admin area."""

    list_display = ("description", "transaction_type", "category", "amount", "date")
    list_filter = ("transaction_type", "category", "date")
    search_fields = ("description", "category")
    ordering = ("-date", "-created_at")

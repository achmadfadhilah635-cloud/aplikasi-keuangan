from django.contrib import admin
from .models import Income, Bill


@admin.register(Income)
class IncomeAdmin(admin.ModelAdmin):
    list_display = ("user", "amount", "date", "sources")
    search_fields = ("user__username", "sources", "description")
    list_filter = ("date", "sources")


@admin.register(Bill)
class BillAdmin(admin.ModelAdmin):
    list_display = ("user", "title", "amount", "category", "status", "date")
    search_fields = ("user__username", "title", "description")
    list_filter = ("date", "category", "status")
    list_editable = ("status",)

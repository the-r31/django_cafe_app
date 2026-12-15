from django.contrib import admin

from .models import Taom


@admin.register(Taom)
class TaomAdmin(admin.ModelAdmin):
    list_display = ('nomi', 'narxi', 'tavsifi')
    search_fields = ('nomi', 'tavsifi')

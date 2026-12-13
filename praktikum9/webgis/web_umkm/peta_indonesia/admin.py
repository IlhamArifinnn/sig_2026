from django.contrib import admin

from .models import Kabkota, Kecamatan, Provinsi


@admin.register(Provinsi)
class ProvinsiAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'alt_name', 'latitude', 'longitude')
    search_fields = ('id', 'name', 'alt_name')
    ordering = ('id',)


@admin.register(Kabkota)
class KabkotaAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'province', 'latitude', 'longitude')
    list_filter = ('province',)
    search_fields = ('id', 'name', 'province__name')
    ordering = ('id',)


@admin.register(Kecamatan)
class KecamatanAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'regency', 'latitude', 'longitude')
    search_fields = ('id', 'name', 'regency__name')
    ordering = ('id',)

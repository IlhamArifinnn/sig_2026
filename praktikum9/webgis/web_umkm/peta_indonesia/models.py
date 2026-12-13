from django.db import models


class Provinsi(models.Model):
    """Model wilayah provinsi yang dipetakan ke tabel PostgreSQL provinces."""

    id = models.BigIntegerField(primary_key=True)
    name = models.CharField(max_length=255)
    alt_name = models.CharField(max_length=255, default='')
    latitude = models.FloatField(default=0)
    longitude = models.FloatField(default=0)

    class Meta:
        db_table = 'provinces'
        verbose_name = 'Provinsi'
        verbose_name_plural = 'Daftar Provinsi'

    def __str__(self):
        return self.name


class Kabkota(models.Model):
    """Model wilayah kabupaten/kota yang berelasi ke Provinsi (tabel regencies)."""

    id = models.BigIntegerField(primary_key=True)
    province = models.ForeignKey(
        Provinsi,
        on_delete=models.CASCADE,
        db_column='province_id',
        related_name='kabkota',
        db_constraint=True,
    )
    name = models.CharField(max_length=255)
    alt_name = models.CharField(max_length=255, default='')
    latitude = models.FloatField(default=0)
    longitude = models.FloatField(default=0)

    class Meta:
        db_table = 'regencies'
        verbose_name = 'Kabupaten/Kota'
        verbose_name_plural = 'Daftar Kabupaten/Kota'

    def __str__(self):
        return self.name


class Kecamatan(models.Model):
    """Model wilayah kecamatan yang berelasi ke Kabkota (tabel districts)."""

    id = models.BigIntegerField(primary_key=True)
    regency = models.ForeignKey(
        Kabkota,
        on_delete=models.CASCADE,
        db_column='regency_id',
        related_name='kecamatan',
        db_constraint=True,
    )
    name = models.CharField(max_length=255)
    alt_name = models.CharField(max_length=255, default='')
    latitude = models.FloatField(default=0)
    longitude = models.FloatField(default=0)

    class Meta:
        db_table = 'districts'
        verbose_name = 'Kecamatan'
        verbose_name_plural = 'Daftar Kecamatan'

    def __str__(self):
        return self.name

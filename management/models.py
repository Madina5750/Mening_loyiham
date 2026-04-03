from django.db import models

class Material(models.Model):
    nomi = models.CharField(max_length=100)
    miqdori = models.FloatField()
    birligi = models.CharField(max_length=20, choices=[('kg', 'kg'), ('m3', 'm3'), ('dona', 'dona')])
    narxi = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return self.nomi

class Ishchi(models.Model):
    ism_sharif = models.CharField(max_length=200)
    lavozimi = models.CharField(max_length=100)
    kunlik_maosh = models.DecimalField(max_digits=10, decimal_places=2)
    telefon = models.CharField(max_length=20)

    def __str__(self):
        return self.ism_sharif

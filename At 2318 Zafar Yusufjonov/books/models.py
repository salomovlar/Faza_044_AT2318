from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200, verbose_name="Kitob nomi")
    author = models.CharField(max_length=200, verbose_name="Muallif")
    emoji = models.CharField(max_length=10, verbose_name="Emoji")
    gradient_start = models.CharField(max_length=7, default="#1e3c72", verbose_name="Gradient boshlang'ich rang")
    gradient_end = models.CharField(max_length=7, default="#2a5298", verbose_name="Gradient oxirgi rang")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.author}"

    class Meta:
        verbose_name = "Kitob"
        verbose_name_plural = "Kitoblar"

class Statistic(models.Model):
    icon = models.CharField(max_length=10, verbose_name="Icon")
    value = models.IntegerField(verbose_name="Qiymat")
    label = models.CharField(max_length=100, verbose_name="Nom")
    order = models.IntegerField(default=0, verbose_name="Tartib")

    def __str__(self):
        return f"{self.label}: {self.value}"

    class Meta:
        verbose_name = "Statistika"
        verbose_name_plural = "Statistikalar"
        ordering = ['order']

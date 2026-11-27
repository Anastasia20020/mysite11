from django.db import models


class Product(models.Model):
    name = models.CharField("Название", max_length=200)
    description = models.TextField("Описание", blank=True)
    price = models.DecimalField("Цена", max_digits=10, decimal_places=2)
    image = models.URLField("Ссылка на изображение", blank=True)
    is_available = models.BooleanField("В наличии", default=True)

    def __str__(self):
        return self.name
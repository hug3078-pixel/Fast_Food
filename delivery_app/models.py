from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Ingredients(models.Model):
    name = models.CharField(max_length=100,)

    def __str__(self):
        return  self.name


class Food(models.Model):
    name = models.CharField(max_length=150)
    price = models.PositiveIntegerField()
    description = models.TextField(blank=True)
    available = models.BooleanField(default=True)

    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name="products",)
    ingredients = models.ManyToManyField(Ingredients, related_name="products",blank=True,)

    def __str__(self):
        return self.name



class FoodInfo(models.Model):
    Food = models.OneToOneField(
        Food,
        on_delete=models.CASCADE,
        related_name="info",
    )

    size = models.CharField(max_length=20)
    wrap = models.CharField(max_length=50)
    country = models.CharField(max_length=50)
    healthy = models.CharField(max_length=20)
    weight = models.PositiveIntegerField(help_text="O'girligi grammda")

    def __str__(self):
        return f"{self.product.name} haqida!"
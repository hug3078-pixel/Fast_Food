from django.contrib import admin
from .models import Category, Ingredient,Food, FoodInfo


admin.site.register(Category),
admin.site.register(Ingredient)
admin.site.register(Food)
admin.site.register(FoodInfo)


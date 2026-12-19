from django.db import models

class Category(models.Model):
    name=models.CharField(max_length=255)

    def __str__(self):
        return self.name

class Items(models.Model):
    title=models.CharField(max_length=255)
    category=models.ForeignKey(Category, on_delete=models.CASCADE, related_name='items')
    price=models.DecimalField(max_digits=10, decimal_places=2)
    is_available=models.BooleanField(default=True)
    photo=models.ImageField(upload_to='media/', null=True, blank=True)


    def __str__(self):
        return f'{self.title}, {self.category.name}'


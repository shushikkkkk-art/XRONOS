from django.db import models
from django.core.validators import MinValueValidator

class Product(models.Model):
    CATEGORY_CHOICES = [
        ('Пицца', 'Пицца'),
        ('Суши', 'Суши'),
        ('Бургеры', 'Бургеры'),
        ('Паста', 'Паста'),
        ('Салаты', 'Салаты'),
        ('Десерты', 'Десерты'),
        ('Напитки', 'Напитки'),
    ]
    
    name = models.CharField(max_length=200, verbose_name='Название')
    price = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        validators=[MinValueValidator(0)],
        verbose_name='Цена'
    )
    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        verbose_name='Категория'
    )
    description = models.TextField(verbose_name='Описание')
    image = models.CharField(
        max_length=300,
        default='https://via.placeholder.com/300x200',
        verbose_name='URL изображения'
    )
    cooking_time = models.PositiveIntegerField(
        default=30,
        verbose_name='Время приготовления (минут)'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['name']
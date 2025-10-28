from django.db import models
from django.contrib.auth.models import AbstractUser

class Category(models.Model):
    category = models.CharField(max_length=30)

class Game(models.Model):
    title = models.CharField(max_length=80)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    description = models.TextField()
    year = models.IntegerField()

from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    """Модель пользователя для каталога игр"""

    avatar = models.ImageField(
        'Аватар',
        upload_to='users/avatars/',
        blank=True,
        null=True
    )
    bio = models.TextField(
        'О себе',
        max_length=300,
        blank=True
    )
    favorite_games = models.ManyToManyField(
        'catalog.Game',
        verbose_name='Любимые игры',
        blank=True
    )

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'

    def __str__(self):
        return self.username

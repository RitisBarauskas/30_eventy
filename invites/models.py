from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название категории')
    description = models.TextField(verbose_name='Описание категории')

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return self.name


class Tag(models.Model):
    name = models.CharField(max_length=50, verbose_name='Название тега')
    slug = models.SlugField(unique=True, verbose_name='Слаг тега')
    color = models.CharField(max_length=7, verbose_name='Цвет тега (HEX код)')

    class Meta:
        verbose_name = 'Тег'
        verbose_name_plural = 'Теги'

    def __str__(self):
        return self.name


class City(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название города')

    class Meta:
        verbose_name = 'Город'
        verbose_name_plural = 'Города'

    def __str__(self):
        return self.name


class Invite(models.Model):
    title = models.CharField(max_length=200, verbose_name='Заголовок приглашения')
    description = models.TextField(verbose_name='Описание приглашения')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='invites', verbose_name='Категория')
    tags = models.ManyToManyField(Tag, related_name='invites', verbose_name='Теги')
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='invites', verbose_name='Город')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    date_event = models.DateTimeField(verbose_name='Дата и время события')
    capacity = models.PositiveIntegerField(verbose_name='Вместимость')
    place = models.CharField(max_length=255, verbose_name='Место проведения')
    organizer = models.ForeignKey(
        'users.User',
        on_delete=models.SET_NULL,
        null=True,
        related_name='organized_invites',
        verbose_name='Организатор'
    )

    class Meta:
        verbose_name = 'Приглашение'
        verbose_name_plural = 'Приглашения'

    def __str__(self):
        return self.title

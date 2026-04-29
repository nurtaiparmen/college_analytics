from django.db import models


class Review(models.Model):
    SOURCE_CHOICES = [
        ('2GIS', '2GIS'),
        ('Instagram', 'Instagram'),
        ('Google', 'Google'),
    ]
    SENTIMENT_CHOICES = [
        ('positive', 'Позитивный'),
        ('negative', 'Негативный'),
        ('neutral', 'Нейтральный'),
    ]

    user_name = models.CharField("Имя пользователя", max_length=100)
    text = models.TextField("Текст отзыва")
    source = models.CharField("Платформа", max_length=20, choices=SOURCE_CHOICES)
    sentiment = models.CharField("Тональность", max_length=20, choices=SENTIMENT_CHOICES)
    created_at = models.DateTimeField("Дата", auto_now_add=True)

    def __str__(self):
        return f"{self.user_name} - {self.source}"


class Competitor(models.Model):
    name = models.CharField("Название колледжа", max_length=200)
    rating = models.FloatField("Рейтинг")

    def __str__(self):
        return f"{self.name} ({self.rating})"


class SocialPost(models.Model):
    platform = models.CharField("Платформа", max_length=50)
    image_url = models.URLField("Ссылка на фото")
    likes = models.IntegerField("Лайки")
    comments = models.IntegerField("Комментарии")
    created_at = models.DateTimeField(auto_now_add=True)
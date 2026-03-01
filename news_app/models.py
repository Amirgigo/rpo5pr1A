from django.db import models

class Category(models.Model):
    name = models.CharField("Имя категории", max_length=100)
     
    def __str__(self):
        return self.name

class Post(models.Model):
    title = models.CharField("Заголовок новости", max_length=255)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Категория")
    content = models.TextField("Описание новости")
    image_url = models.CharField("URL-адрес изображения", max_length=500)
    created_at = models.DateTimeField("Время и дата публикации", auto_now_add=True)

    def __str__(self):
        return self.title

class Adv(models.Model):
    name = models.CharField("Название компании", max_length=255, default="Company name")
    image_url = models.CharField("URL ссылка", max_length=500)

    def __str__(self):
        return self.name
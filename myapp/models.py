from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Санат атауы")

    def __str__(self):
        return self.name

class Post(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Санат")
    title = models.CharField(max_length=200, verbose_name="Тақырыбы")
    content = models.TextField(verbose_name="Мәтіні")
    image = models.ImageField(upload_to='', blank=True, null=True, verbose_name="Сурет")
    author = models.CharField(max_length=100, verbose_name="Авторы")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Жарияланған уақыты")

    def __str__(self):
        return self.title

class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments', verbose_name="Мақала")
    author = models.CharField(max_length=100, verbose_name="Пікір қалдырушы")
    text = models.TextField(verbose_name="Пікір мәтіні")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.author} пікірі"
from django.contrib.auth import get_user_model
from django.db import models

from webapp.validators import MinValueValidator


class Comment(models.Model):
    article = models.ForeignKey('webapp.Article', related_name='comments', on_delete=models.CASCADE,
                                verbose_name='Статья')
    text = models.TextField(max_length=600, verbose_name='Комментарий')
    author = models.ForeignKey(get_user_model(), related_name='comments', on_delete=models.CASCADE,verbose_name='Автор')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")
    like_counter = models.IntegerField(default=0, validators=[MinValueValidator(0)], null=False, blank=False, verbose_name='Колличество лайков')


    def __str__(self):
        return f'{self.pk} - {self.text[:20]}'

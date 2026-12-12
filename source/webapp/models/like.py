from django.contrib.auth import get_user_model
from django.db import models


class Like(models.Model):
    author = models.ForeignKey(get_user_model(), related_name='likes', on_delete=models.CASCADE,verbose_name='Автор')
    article = models.ForeignKey('webapp.Article', related_name='likes', on_delete=models.CASCADE, verbose_name='Статья')

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["author", "article"],
                name="unique_like_per_user_and_article",
            ),
        ]
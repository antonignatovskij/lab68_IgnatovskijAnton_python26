from django.contrib.auth import get_user_model
from django.db import models


class CommentLike(models.Model):
    author = models.ForeignKey(get_user_model(), related_name='comment_likes', on_delete=models.CASCADE,verbose_name='Автор')
    comment = models.ForeignKey('webapp.Comment', related_name='likes', on_delete=models.CASCADE, verbose_name='Комментарий')

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["author", "comment"],
                name="unique_like_per_user_and_comment",
            ),
        ]
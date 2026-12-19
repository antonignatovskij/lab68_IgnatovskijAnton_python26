from rest_framework import serializers

from webapp.models import Comment

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['id', 'article', 'text', 'author', 'created_at', 'updated_at']
        read_only_fields = ['id', 'article', 'author', 'created_at', 'updated_at']





# article = models.ForeignKey('webapp.Article', related_name='comments', on_delete=models.CASCADE,
#                                 verbose_name='Статья')
#     text = models.TextField(max_length=600, verbose_name='Комментарий')
#     author = models.ForeignKey(get_user_model(), related_name='comments', on_delete=models.CASCADE,verbose_name='Автор')
#     created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
#     updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")
#     like_counter = models.IntegerField(default=0, validators=[MinValueValidator(0)], null=False, blank=False, verbose_name='Колличество лайков')